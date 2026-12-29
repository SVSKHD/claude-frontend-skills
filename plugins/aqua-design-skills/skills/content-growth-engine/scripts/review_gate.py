#!/usr/bin/env python3
"""Offline metadata proposal validator; never writes, schedules, or calls platforms."""
import json
import sys
from datetime import datetime, timezone
from urllib.parse import urlparse

FIELDS = {"title", "description", "caption", "hashtags", "tags", "cover"}
CHECKS = {"content_match", "factual_review", "originality_review", "account_verified",
          "no_duplicate", "cooldown_ok"}

def timestamp(value):
    try:
        if not isinstance(value, str):
            return None
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return dt if dt.tzinfo is not None else None
    except ValueError:
        return None

def validate(p, now=None):
    now = now or datetime.now(timezone.utc)
    errors, manual = [], []
    if not isinstance(p, dict):
        return {"status": "BLOCKED", "errors": ["proposal must be an object"], "manual_fields": []}
    for key in ("brand", "platform", "account_id", "post_id", "expected_version", "observed_version"):
        if not isinstance(p.get(key), str) or not p[key].strip():
            errors.append(f"missing {key}")
    if p.get("expected_version") != p.get("observed_version"):
        errors.append("stale metadata version")
    if timestamp(p.get("proposed_at")) is None:
        errors.append("missing timezone-aware proposed_at")
    mode = p.get("mode")
    if mode not in ("propose", "apply"):
        errors.append("invalid mode")
    evidence = p.get("evidence")
    kinds = set()
    if not isinstance(evidence, list):
        errors.append("missing evidence list")
    else:
        for i, e in enumerate(evidence):
            if not isinstance(e, dict):
                errors.append(f"invalid evidence {i}")
                continue
            url = e.get("source_url")
            try:
                parsed = urlparse(url) if isinstance(url, str) else None
                valid_url = parsed and parsed.scheme in ("https", "http") and parsed.netloc
            except ValueError:
                valid_url = False
            if not valid_url or not timestamp(e.get("observed_at")) or not isinstance(e.get("observation"), str) or not e["observation"].strip():
                errors.append(f"invalid evidence {i}")
                continue
            if isinstance(e.get("kind"), str):
                kinds.add(e["kind"])
    if not {"competitor_title", "own_content"}.issubset(kinds):
        errors.append("require own-content and competitor-title evidence")
    baseline = p.get("baseline")
    if not isinstance(baseline, dict) or not timestamp(baseline.get("captured_at")) or not isinstance(baseline.get("metrics"), dict):
        errors.append("missing timestamped baseline")
    changes = p.get("changes")
    if not isinstance(changes, dict) or not changes:
        errors.append("missing changes")
        changes = {}
    for field, change in changes.items():
        if field not in FIELDS:
            errors.append(f"disallowed field: {field}")
            continue
        if not isinstance(change, dict) or "before" not in change or "after" not in change or change["before"] == change["after"]:
            errors.append(f"missing distinct before/after: {field}")
            continue
        capability = change.get("capability")
        if capability == "manual_or_unknown":
            manual.append(field)
        elif capability != "verified_api":
            errors.append(f"invalid capability: {field}")
    checks = p.get("checks", {})
    if not isinstance(checks, dict):
        errors.append("invalid checks")
        checks = {}
    if mode == "apply":
        for key in sorted(CHECKS):
            if checks.get(key) is not True:
                errors.append(f"unverified check: {key}")
        policy = p.get("policy")
        if not isinstance(policy, dict):
            errors.append("missing explicit approval policy")
        else:
            if policy.get("enabled") is not True or not isinstance(policy.get("approval_ref"), str) or not policy["approval_ref"].strip():
                errors.append("missing enabled approval reference")
            for key in ("brand", "platform", "account_id"):
                if p.get(key) != policy.get(key):
                    errors.append(f"policy mismatch: {key}")
            expires = timestamp(policy.get("expires_at"))
            if expires is None or expires <= now:
                errors.append("policy expired or invalid")
            fields = policy.get("allowed_fields")
            if not isinstance(fields, list) or not all(isinstance(f, str) for f in fields) or set(changes) - set(fields):
                errors.append("changes outside approved fields")
        if manual:
            errors.append("manual/unknown fields cannot be applied automatically")
        if isinstance(baseline, dict) and not baseline.get("metrics"):
            errors.append("baseline metrics must state available or unavailable values")
    status = "BLOCKED" if errors else ("PROPOSED_ONLY" if mode == "propose" else "READY_FOR_AGENT")
    return {"status": status, "errors": errors, "manual_fields": manual,
            "note": "Offline validation only; verify actual policy, sources, account, capabilities and version before any write."}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: review_gate.py proposal.json")
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            result = validate(json.load(f))
    except (OSError, ValueError) as exc:
        result = {"status": "BLOCKED", "errors": [str(exc)]}
    print(json.dumps(result, indent=2))
    sys.exit(1 if result["status"] == "BLOCKED" else 0)
