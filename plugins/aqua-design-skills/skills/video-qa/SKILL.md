---
name: video-qa
description: Check rendered short-form video quality, logo coverage, typography, factual claims, duration, resolution, audio and scene continuity before publishing.
---
# Video QA
- Verify final file with ffprobe if available: H.264 MP4, 1080×1920, 30 fps default; check duration, audio presence if requested, and platform-specific constraints against current documented requirements. Report actual values.
- Inspect contact sheet plus first/last and transition frames at full mobile resolution; confirm no clipping, blank frames, bad contrast, misplaced labels, text shaping errors, or platform-unsafe layout.
- Check actual logo provenance and overlay on 100% of frames: verify composition layer spans entire duration; sample transitions, and, where renderer supports it, inspect every frame or mask/template match with tolerance. Never describe a sample as full verification.
- Validate factual/product claims and data; verify captions/transcript timing and pronunciation with human review if needed. Do not claim audio was heard if not inspected.
- Record renderer, model/provider, asset provenance, costs, CPU runtime, and any fallback. Preserve original project and output a draft, report limitations.
- Aquakart reels: run `aquakart-reel-style/template/gates.py` (hook, movement, brightness, silence, static time, transition variety, logo on every frame, caption and pronunciation checks). Any FAIL blocks the draft; report NOT CHECKED items as such.
- Retention review: watch the opening two seconds muted as a sequence of frames. Is the problem obvious without sound or text? Is anything on screen still for a second, especially at the end?
- Physical review at full size: flames on their wicks, droplets on the lip, reflections matching, no upscaled macro, no highlight clipping to yellow or green.
- Pass criteria: no unresolved blocking visual errors, factual issues, missing rights/brand assets, or unauthorized costs. Never schedule/upload/publish without explicit user authorization.
- For Aquakart narration, confirm the voice received the output of `voice-sync/narration/narrate.py`, and that no respelling (for example క్యాల్షియం) appears in captions or on-screen text. List any dictionary terms still awaiting owner approval.

- For owner-authorized scheduled Aquakart reels, additionally run `aquakart-reel-style/template/prepublish.py` against the run manifest. Every measurable gate must actually PASS: NOT CHECKED or missing results are blocking. Verify the initial aligned spoken hook, all required skill evidence and final master hash. Do not imply the checker proves model invocation, human pronunciation or factual review on its own.
