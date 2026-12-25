#!/usr/bin/env python3
"""Fail-closed local preflight for an authorized scheduled Aquakart reel.

This does not publish or grant permissions. Run on the final master immediately
before MCP upload; the worker still enforces its own authorization.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLOTS = {"06:00": "information", "12:00": "information", "18:00": "sales"}
WEEKLY = ("ig-audit", "ig-viral", "ig-plan")
DAILY = ("instagram-brands", "ig-reel", "aquakart-motion-studio", "motion-direction",
         "aquakart-brand", "voice-sync", "ig-caption", "video-qa")
CHECKS = ("commercial_use_confirmed", "approved_voice_and_pronunciations",
          "claims_verified", "original_brand_assets_verified", "visual_review_passed",
          "caption_sync_verified")
GATES = {
    "stream", "loudness", "duration", "opening moves from frame 1",
    "opening brightness", "no static second", "no repeated frames",
    "visual change every 5 s", "no single-frame pops", "varied transitions",
    "logo on every frame", "first word by 2 s", "no silence over 1 s",
    "ending length", "caption order", "voice present in every caption word",
    "voice silent at transitions", "hook readable", "labels held 1.2 s",
    "no voice spelling on screen",
}
PLATFORMS = {"instagram", "threads", "youtube"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def file_in(root, relative):
    require(isinstance(relative, str) and relative, "Missing artifact path")
    candidate = Path(relative)
    require(not candidate.is_absolute(), "Artifact path must be relative")
    path = (root / candidate).resolve()
    require(path.is_relative_to(root), "Artifact outside the reel run directory")
    require(path.is_file() and path.stat().st_size > 0, f"Missing/empty artifact: {relative}")
    return path


def normalized(text):
    require(isinstance(text, str), "Expected text")
    return "".join(c for c in unicodedata.normalize("NFC", text)
                   if not c.isspace() and not unicodedata.category(c).startswith("P"))


def verify_stage(root, stages, name, no_data=False):
    row = stages.get(name, {})
    allowed = {"pass", "no_data"} if no_data else {"pass"}
    require(row.get("status") in allowed, f"Required skill not completed: {name}")
    file_in(root, row.get("evidence"))
    require(isinstance(row.get("summary"), str) and row["summary"].strip(),
            f"Missing skill summary: {name}")


def validate(run_path):
    root = run_path.resolve().parent
    run = read_json(run_path)
    require(run.get("schema") == 1, "Unsupported workflow schema")
    require(isinstance(run.get("run_id"), str) and run["run_id"].strip(), "Missing run ID")
    require(isinstance(run.get("topic"), str) and run["topic"].strip(), "Missing topic")
    when = datetime.fromisoformat(run["publish_at"])
    require(when.tzinfo is not None, "publish_at must include an offset")
    local = when.astimezone(ZoneInfo("Asia/Kolkata"))
    slot = local.strftime("%H:%M")
    require(slot in SLOTS and run.get("category") == SLOTS[slot], "Wrong IST slot/content category")

    weekly = run["weekly"]
    reviewed = date.fromisoformat(weekly["reviewed_on"])
    require(timedelta(0) <= local.date() - reviewed <= timedelta(days=7),
            "Weekly review is missing, future-dated or stale")
    for name in WEEKLY:
        verify_stage(root, weekly["stages"], name, no_data=name != "ig-plan")
    for name in DAILY:
        verify_stage(root, run["stages"], name)
    if run["category"] == "sales":
        verify_stage(root, run["stages"], "product-cinematography")
        require(isinstance(run.get("product_reference"), str) and run["product_reference"].strip(),
                "Sales reel needs an actual product reference")
    if run.get("technical_explainer") is True:
        verify_stage(root, run["stages"], "technical-explainer")

    for name in CHECKS:
        require(run["checks"].get(name) is True, f"Required review not confirmed: {name}")
    require(run["checks"].get("pending_pronunciations") == [], "Unapproved or missing pronunciation check")
    hook = run["hook"]
    candidates = hook["candidates"]
    require(isinstance(candidates, list) and len(candidates) >= 5 and
            all(isinstance(c, str) and c.strip() for c in candidates) and
            len({normalized(c) for c in candidates}) >= 5, "Need five distinct hook candidates")
    require(hook.get("chosen") in candidates, "Selected hook must be one of the candidates")
    require(isinstance(hook.get("rationale"), str) and hook["rationale"].strip(), "Missing hook rationale")
    require(hook.get("visual_frame_one") is True and hook.get("text_frame_one") is True,
            "Visual and text hook must appear from frame one")

    assets = {name: file_in(root, run["assets"].get(name))
              for name in ("video", "timeline", "voice", "spec", "metadata")}
    require(assets["video"].suffix.lower() == ".mp4", "Final asset must be MP4")
    timeline = read_json(assets["timeline"])
    words = [w for scene in timeline["scenes"] for line in scene["lines"] for w in line["words"]]
    require(len(words) >= 2, "Missing aligned narration words")
    require(0 <= float(words[0][1]) <= 0.5, "Spoken hook starts too late")
    joined = ""
    target = normalized(hook["chosen"])
    spoken = False
    for word, start, end in words:
        if float(end) > 2.0:
            break
        joined += normalized(word)
        if joined == target:
            spoken = True
            break
    require(spoken, "Selected spoken hook must match the initial aligned words and finish by 2 seconds")

    metadata = read_json(assets["metadata"])
    require(set(metadata) == PLATFORMS, "Need separate metadata for all three platforms")
    for platform, key in (("instagram", "caption"), ("threads", "text"), ("youtube", "title"),
                          ("youtube", "description")):
        require(isinstance(metadata[platform].get(key), str) and metadata[platform][key].strip(),
                f"Missing {platform} {key}")
    require(metadata["youtube"].get("language") == "te", "YouTube language must be Telugu")
    req = run["publish_request"]
    require(set(req.get("platforms", [])) == PLATFORMS, "Scheduled reel must target all three platforms")
    require(req.get("preBranded") is True and req.get("publishMode") == "auto_now",
            "Use preBranded=true and auto_now; no CRM schedules")
    return run, assets


def validate_gate_output(returncode, output):
    require(returncode == 0, "Video QA process failed")
    found = {}
    for line in output.splitlines():
        match = re.match(r"^(PASS|FAIL|NOT CHECKED)\s+([^:]+):", line)
        if match:
            status, name = match.groups()
            require(name not in found, f"Duplicate QA gate: {name}")
            found[name] = status
    require(GATES <= set(found), "Missing required video QA results")
    require(all(status == "PASS" for status in found.values()),
            "Video QA has FAIL or NOT CHECKED results")


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def preflight(run_path):
    run, a = validate(run_path)
    # Work directory matters for relative logo paths inside the spec.
    before = sha256(a["video"])
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("gates.py")),
                             str(a["video"]), str(a["timeline"]), str(a["voice"]), str(a["spec"])],
                            cwd=run_path.resolve().parent, text=True, capture_output=True)
    print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, file=sys.stderr, end="")
    validate_gate_output(result.returncode, result.stdout)
    require(sha256(a["video"]) == before, "Video was modified during QA")
    print(json.dumps({"result": "READY_FOR_AUTHORIZED_UPLOAD",
                      "run_id": run["run_id"], "video_sha256": before}, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_json", type=Path)
    args = parser.parse_args()
    try:
        preflight(args.run_json)
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, OSError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
