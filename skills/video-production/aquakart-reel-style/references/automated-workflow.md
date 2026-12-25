# Aquakart scheduled publishing: required skill stages

This contract governs **owner-authorized recurring reels**, not drafts or manual experiments. Claude owns production and publication timing; CRM stores and publishes the finished MP4. Never create a second recurring scheduler in CRM. A standing authorization covers only the agreed schedule, platforms and providers, not new costs, rights, channels or unrelated actions.

## Schedule (Asia/Kolkata)

| Publishing slot | Required category |
| --- | --- |
| 06:00 | Information: education, experiment, common problem |
| 12:00 | Information: tips, comparisons, treatment knowledge |
| 18:00 | Sales: real Aquakart product, verified features and one useful CTA |

Plan and render ahead of the slot. Rotate product families, topics, hooks and palettes, retaining the premium visual standard. Do not repeat the same post. If a gate fails, fix it or skip the slot and report the blocker; never compensate by lowering quality or posting duplicates.

## Weekly review (Monday 07:00 IST)

Invoke `instagram-brands` to select Aquakart. Invoke `ig-audit` on actual CRM/platform analytics, `ig-viral` on legitimately accessible niche evidence, and `ig-plan` to make the next seven days' plan. Compare like-for-like content ages (24 h, 72 h, 7 days), with platform-specific reach, retention, skips, shares, saves, follows, enquiries and sales where available. Record sample sizes and unknown metrics. A low sample is not proof of a bad hook; do not fabricate views, sources or scores. If no analytics/research data is available, record `no_data` and evidence of that limitation for ig-audit/ig-viral; still create a real plan. Monday's 06:00 reel can use the prior Monday's review. Copy the review artifacts into each reel run directory.

## Each reel, in execution order

1. **instagram-brands**: select Aquakart, use Telugu-safe helpers; upstream ig-human must never strip Telugu joiners.
2. **ig-reel**: use its hook formulas to develop at least five distinct short spoken hooks. Record candidates, score/rationale (a rubric, not a performance prediction), selection, script and timed beats. Align visual, spoken and written hook: problem/surprise and legible text on frame one, voice begins by 0.5 seconds, selected spoken hook ends by 2 seconds. Lead with the viewer's question, not brand intro or festival greeting. Do not use a text-only hook.
3. **aquakart-motion-studio + motion-direction**: storyboard and render at Christmas V2 quality or higher; use **technical-explainer** whenever explaining a mechanism and **product-cinematography** for the sales slot. Use actual catalog references, not fabricated specifications. Use the other motion skills where they materially help. **ig-repurpose** for a reel adapted from an Aquakart blog; keep its provenance. **ig-human** can refine English metadata only.
4. **aquakart-brand + voice-sync**: source the original logo, use the authorized Telugu voice with the approved pronunciation dictionary, verify caption sync on final speech and resolve pending pronunciations. Confirm AI Awaaz commercial-use rights and use existing budget permissions. Never invent word times, claim to have heard audio, or mark an uncertain pronunciation approved.
5. **ig-caption**: create the Instagram caption; use separate Threads text and YouTube metadata from the platform SEO reference. Keep captions legible, claims accurate and one CTA. Set YouTube visibility/disclosures truthfully.
6. **video-qa**: inspect actual master, frame one, transitions, labels and ending; run the measurable gates. Save actual skill results and evidence in the run directory, not a fabricated checklist. Human/visual/semantic checks must be truthful; if the task needs a review that has not happened, do not mark it complete.

## Machine-readable preflight (mandatory before MCP upload)

Each run has its own folder. Write `run.json` with the contract below. Evidence paths identify nonempty run-local transcripts, outputs or reports from the **actual skill invocation**. A `pass` is not a substitute for evidence; for unavailable research use an explicit no-data report. Keep these files with the master, final timeline, voice-only WAV, spec and platform metadata. Do not put credentials or account secrets in them. See `template/test_prepublish.py` for a complete sample fixture, not production data.

| run.json field | Required value |
| --- | --- |
| schema, run_id, topic | 1, unique ID, real topic |
| publish_at, category | ISO 8601 timestamp with offset; information or sales matching the slot |
| weekly | reviewed_on (YYYY-MM-DD, <=7 days old), stages map (ig-audit, ig-viral, ig-plan) |
| stages | map of each required daily skill to {status: "pass", evidence: relative file path, summary: factual text}; same structure for weekly stages; audit/viral may be "no_data" |
| technical_explainer | true if mechanism is explained; then record technical-explainer |
| product_reference | actual catalog reference for sales; also record product-cinematography |
| checks | commercial_use_confirmed, approved_voice_and_pronunciations, claims_verified, original_brand_assets_verified, visual_review_passed, caption_sync_verified all true; pending_pronunciations must be [] |
| hook | candidates (5+ distinct strings), chosen (spoken hook in candidates), rationale, visual_frame_one=true, text_frame_one=true |
| assets | relative paths to video (final MP4), timeline (aligned words JSON), voice (voice-only WAV), spec (gates input JSON), metadata (platform JSON) |
| publish_request | platforms ["instagram","threads","youtube"], preBranded true, publishMode "auto_now" |

Platform metadata JSON has instagram.caption, threads.text, youtube.title, youtube.description and youtube.language="te", plus the appropriate platform fields. The gate spec must provide the logo, transition types, hook and label timings; missing required measurement evidence blocks the scheduled upload.

Run from the installed skill's actual directory (resolve the installation, including plugin copies):

```bash
python3 /path/to/aquakart-reel-style/template/prepublish.py /path/to/run/run.json
```

It validates the contract, examines aligned initial words, **runs the actual gates.py on the final master**, rejects any missing/FAIL/NOT CHECKED gate and emits READY_FOR_AUTHORIZED_UPLOAD with the video's SHA-256 only if successful. Do not edit or substitute the master after QA. Save this output; ensure the MP4 supplied to MCP matches the hash. The local preflight cannot attest that a model honestly invoked a skill, heard audio, or enforced a claim; the evidence and reviews must be genuine. It is a local fail-closed workflow gate, not an MCP server permission or a security boundary.

Then use the live MCP schemas to verify platform connections and the authorized automatic-publishing master switch. Upload one original MP4 with preBranded=true, wait for readiness, and request auto_now for all three destinations. Confirm each platform outcome (public visibility where intended) and preserve the CRM record ID and URLs. Retry failures only for the affected destination. Never silently fall back to manual approval, duplicate an upload, or claim publication merely because an upload succeeded. No new CRM recurring jobs.

If a gate, required review, license, permission, or live connection is missing, log the blocker and stop. No upload or publication on incomplete evidence.

## Tests

```bash
cd /path/to/aquakart-reel-style/template
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_prepublish
```
