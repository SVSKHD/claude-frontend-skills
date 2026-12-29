# Existing content and auto-update agent

## Default safe mode
Audit existing published content first; route approved metadata improvements to the existing auto-update agent if verified. Read deployment docs, repo contracts, agent registry, task logs and account mapping before integration. Do not start competing schedulers, silently change live posting jobs, or create new credentials. Inspect API scopes and platform support for each field using current official documentation and a read-only probe; missing support means manual handoff.

## Backlog
1. Reconcile owned post IDs against the actual account; deduplicate by platform/account/post ID. Store source media reference, publish URL, original metadata snapshot, current version, timestamp, observed metrics and evidence. Separate missing local media from missing platform data.
2. Audit current title/caption, description, hashtags, cover if available, transcript/visuals, topic and relevant competitors. Establish baseline and what is actually weak. Keep strong performers untouched unless justified. Avoid historic festival/event updates unless they remain relevant.
3. Prepare an original title and alternatives, caption/description changes, relevant keywords and proposed cover. Do not misstate the content or use a title simply because another creator performed well. Each recommendation needs links and specific rationale; state uncertainty.
4. Choose: KEEP, PROPOSE METADATA UPDATE, MANUAL COVER, FUTURE REMAKE, CORRECT FACTUAL ERROR, or BLOCKED. Never replace footage, delete/archive or repost automatically. Preserve comments, engagement, video ID, URL and existing content.
5. Make a field-level before/after diff and approval scope. Read [research.md](research.md) for evidence rules. Run `python3 scripts/review_gate.py proposal.json` from the skill directory; it only validates a local proposal, not access or analytics. Treat READY_FOR_AGENT as a validation result, not authorization independent of the approved policy.
6. Re-read latest metadata and verify expected version/snapshot, account identity, policy, lease and field capabilities immediately before writing. Patch only supported approved fields. Store exact before state; on failure report, retry only transient failures with bounded backoff and idempotency; re-read on ambiguous success. Never overwrite concurrent user edits. Record actual response and verified remote metadata.
7. Track 24h, 72h, 7d post-edit performance and before baseline at comparable windows. Avoid unnecessary churn; recommend a 7-day observation/cooldown unless factual correction or explicitly approved. Rollback uses the same verification/approval process and must not overwrite a later manual edit.

## Platform constraints
Verify current official docs every implementation/release; the following is guidance, not guaranteed current connector behavior.
- YouTube: authorized owner metadata update via videos.update; retrieve current snippet first, merge allowed fields and include required title/categoryId; preserve existing writable snippet fields (including tags, description and language) rather than clearing omitted values. Avoid touching status/privacy unless separately authorized. Active title experiments may block edits. Shorts covers are commonly selected from existing frames in YouTube app; do not promise a custom thumbnail API for Shorts. Official docs: https://developers.google.com/youtube/data/reference/rest/v3/videos/update and https://support.google.com/youtube/answer/10343433.
- Instagram: caption/hashtags and eligible cover changes may be possible in the official app. Verify actual account and documented API write capability; publishing privileges alone do not establish ability to edit a published Reel. Use a manual review queue if API update unsupported. Do not rely on undocumented endpoints or automate around controls.
- Threads/other: verify exact platform APIs, edit windows and supported fields. Do not assume the same capabilities.
- For existing video itself, offer improved future content (not replacing media under existing post ID). New uploads require separate approval through the existing publisher.

## Authorization model
Default AUDIT/PROPOSE. APPLY requires explicit user approval for the change or a previously explicit enabled auto-update policy that covers verified brand/account, platform, fields and scope. Record the real approval reference, expiry and batch cap (recommend starting 3–5 eligible posts per brand in a controlled pilot). Never fabricate policy/approval; do not use this skill creation as consent for live edits. Require separate approval for deletion, repost, privacy changes, production rollout, schedules, and unsupported/manual steps. Do not silently expand scope.

## Proposal JSON for the deterministic dry-run gate
The gate never makes network requests. Inputs:
- brand, platform, account_id, post_id, expected_version, observed_version (actual unchanged value), proposed_at (ISO date-time).
- mode: propose or apply.
- evidence: array of objects with source_url, observed_at and observation (actual competitor/search or own evidence); include at least one competitor_title and one own_content observation kind.
- changes: object keyed by title, description, caption, hashtags, tags, or cover; each value has before, after, capability = verified_api or manual_or_unknown. Cover may be eligible only if verified for the actual format/account.
- baseline: object with captured_at and metrics (available values; unavailable metrics null; do not fake data).
- policy when apply: enabled true, approval_ref, brand, platform, account_id, allowed_fields, expires_at.
- checks: content_match, factual_review, originality_review, account_verified, no_duplicate, cooldown_ok: true only after real verification.
Use the validator output as one precondition, plus authoritative policy/account/lease checks. A passed gate is not proof that factual claims or evidence are valid; humans/agent must verify those.
