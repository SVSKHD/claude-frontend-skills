#!/usr/bin/env python3
"""content_record.py RUN_FOLDER [--index FILE]   does this piece of Aquakart content meet the content framework?

Reads content-record.json (fields: ../references/record.md). For reels it also measures run.json's timeline and spec. Exit code 1 and plain reasons when not.
It cannot know whether a skill was really used or a score is honest; it refuses missing evidence, impossible values and scores under 80."""
import datetime as dt, json, struct, sys
from pathlib import Path
CHECKS = ("hook", "educational_accuracy", "product_accuracy", "pronunciation", "logo_branding", "visual_hierarchy", "animation_quality", "subtitle_sync", "retention", "format_safe_zones", "cta")
ALL = {"instagram-brands", "aquakart-brand", "ig-caption", "design-for-video"}
VIDEO = {"ig-reel", "aquakart-motion-studio", "aquakart-reel-style", "motion-direction", "kinetic-typography", "premium-transitions", "voice-sync", "video-qa"}
FORMATS = {"reel": (ALL | VIDEO, ("hook", "information", "rehook", "demonstration", "takeaway", "cta"), (27.9, 40.1)), "greeting-reel": (ALL | VIDEO, ("hook", "wish", "cta"), (14.9, 20.1)), "post": (ALL | {"banner-design"}, (), None)}
MAY_BE_NULL = {"post": {"pronunciation", "animation_quality", "subtitle_sync", "product_accuracy"}, "greeting-reel": {"educational_accuracy", "product_accuracy"}, "reel": {"product_accuracy"}}
MIN = 80


def size(p):
    """(width, height) of a PNG or JPEG, without any library."""
    b = p.read_bytes()
    if b[:8] == b"\x89PNG\r\n\x1a\n": return struct.unpack(">II", b[16:24])
    i = 2
    while b[:2] == b"\xff\xd8" and i < len(b) - 9:
        m, n = b[i + 1], struct.unpack(">H", b[i + 2:i + 4])[0]
        if m in (0xC0, 0xC1, 0xC2): h, w = struct.unpack(">HH", b[i + 5:i + 9]); return w, h
        i += 2 + n
    return None


def flat(t): return "".join(c for c in t if c.isalnum() or ord(c) > 0x900).lower()


def check(run):
    bad = []; need = lambda ok, why: bool(ok) or bad.append(why); R = json.loads((run / "content-record.json").read_text(encoding="utf-8")); f = R.get("format")
    if f not in FORMATS or R.get("schema") != 1: return ["schema must be 1 and format one of " + ", ".join(FORMATS)], R
    skills, parts, length = FORMATS[f]

    def file(p, least=1):
        q = (run / str(p or "")).resolve(); return q if p and not Path(str(p)).is_absolute() and q.is_relative_to(run.resolve()) and q.is_file() and q.stat().st_size >= least else None
    S = R.get("skills") or {}
    for s in sorted(skills): need(s in S, f"skill not used: {s}")
    for s, p in S.items(): need(file(p, 40), f"no evidence for the skill {s}")
    if f == "reel" and R.get("product") or f == "reel" and str(R.get("id", "")).endswith("1800"): need("product-cinematography" in S, "a product is shown, so product-cinematography is needed")
    Q = R.get("scores") or {}
    for k in CHECKS:
        x = Q.get(k) or {}; v = x.get("score"); need(len(str(x.get("finding", "")).strip()) >= 25, f"{k}: say what was seen")
        if v is None: need(k in MAY_BE_NULL[f], f"{k}: not scored")
        else: need(isinstance(v, (int, float)) and not isinstance(v, bool) and MIN <= v <= 100, f"{k}: {v} is not between {MIN} and 100")
        if x.get("first_score") is not None: need(str(x.get("fix", "")).strip(), f"{k}: say what was changed after the first score")
    need(set(Q) <= set(CHECKS), "unknown check in scores"); V = [x["score"] for x in Q.values() if isinstance(x, dict) and isinstance(x.get("score"), (int, float))]
    need(len(V) < 6 or len(set(V)) > 1, "every score is the same: score each check by itself"); need(R.get("judged_by"), "say who judged")
    D = R.get("design") or {}; need(D.get("lead") and D.get("palette") and D.get("layout") and D.get("differs_from"), "design: lead, palette, layout and differs_from are needed")
    if f == "post":
        p = file(R.get("image"), 20000); need(p and size(p) in ((1080, 1350), (2160, 2700)), "the image must be 1080x1350 or exactly twice that"); c = file(R.get("caption")); need(c and len(c.read_text(encoding="utf-8")) <= 2200, "the caption file is missing or too long"); need(R.get("alt"), "alt text is missing"); return bad, R
    for k in ("instagram", "youtube"): c = file((R.get("covers") or {}).get(k), 20000); need(c and size(c) == (1080, 1920), f"cover for {k}: 1080x1920 is needed")
    J = json.loads((run / "run.json").read_text(encoding="utf-8")); T = json.loads((run / J["assets"]["timeline"]).read_text(encoding="utf-8")); G = json.loads((run / J["assets"]["spec"]).read_text(encoding="utf-8")); W = [w for s in T["scenes"] for l in s["lines"] for w in l["words"]]; d = float(T["duration"])
    need(length[0] <= d <= length[1], f"{d:.1f} s is not the length of a {f}"); h = G.get("hook") or {}
    need(W and float(W[0][1]) <= .5, "the voice starts after 0.5 s"); need(float(h.get("last_line_from", 9)) <= .3, "the whole hook text must be readable almost at once, by 0.3 s")
    P = R.get("structure") or {}; A = [P.get(k) for k in parts]; ok = all(isinstance(a, (int, float)) for a in A) and all(a < b for a, b in zip(A, A[1:]))
    need(ok, "structure: start times in order are needed for " + ", ".join(parts))
    if ok:
        need(A[0] <= .1, "the hook starts at 0"); need(A[-1] < d - 1.5, "the call to action is too short to read")
        near = lambda t: min(abs(float(w[1]) - t) for w in W) <= 1.0
        for k, a in zip(parts, A): need(near(a), f"structure: no word is spoken near the start of {k} ({a} s)")
        if f == "reel": need(.25 * d <= P["rehook"] <= .6 * d, f"the rehook at {P['rehook']} s is outside 25 to 60 % of the reel")
    if f == "reel":
        q = flat(R.get("rehook_text", "")); need(len(q) >= 6 and q in flat("".join(w[0] for w in W)), "rehook_text is not in the spoken words"); need(len(str(R.get("takeaway", ""))) >= 15, "takeaway is missing"); n = R.get("next") or {}; need(n.get("kind") in ("series", "related") and n.get("topic") and n.get("how"), "next: which planned topic continues this one, and how")
    return bad, R


def main(a):
    run = Path(a[0]); index = Path(a[a.index("--index") + 1]) if "--index" in a else None
    try: bad, R = check(run)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as e: bad, R = [f"content record not readable: {type(e).__name__}: {e}"], {}
    if bad: print("BLOCKED by the content framework: " + "; ".join(bad)); return 1
    if index:
        L = [l for l in index.read_text(encoding="utf-8").splitlines() if l and json.loads(l)["id"] != R["id"]] if index.exists() else []
        L.append(json.dumps(dict(id=R["id"], format=R["format"], title=R.get("title"), at=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), scores={k: v["score"] for k, v in R["scores"].items()}, improved=[k for k, v in R["scores"].items() if v.get("first_score") is not None], skills=sorted(R["skills"]), record=str(run.resolve() / "content-record.json")), ensure_ascii=False))
        t = index.with_name(index.name + ".tmp"); t.write_text("\n".join(L) + "\n", encoding="utf-8"); t.replace(index)
    print("PASS  meets the content framework: " + ", ".join(f"{k} {v['score']}" for k, v in R["scores"].items() if v["score"] is not None)); return 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]) if len(sys.argv) > 1 else __doc__)
