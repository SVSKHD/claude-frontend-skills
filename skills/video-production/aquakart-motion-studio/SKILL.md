---
name: aquakart-motion-studio
description: Plan, create, review and render original premium short-form product, sales and educational videos for Aquakart. Route video projects through the appropriate motion, caption, brand and QA skills.
---
# Aquakart Motion Studio

**Start with `aquakart-content-framework`**: it names the skills, story structure, checks and content record for every Aquakart piece.
Use this as the video orchestration entry point, not the frontend premium-ui-ux skill.

## Mandatory standards
For every Aquakart reel read `aquakart-reel-style/references/production-standards.md` before the storyboard, and `references/platform-seo.md` there before writing titles or captions. Their gates (`aquakart-reel-style/template/gates.py`) must pass before a draft is shown. If anything below differs, the standards win.

## Scheduled Aquakart workflow (required)
For owner-authorized recurring reels, read `aquakart-reel-style/references/automated-workflow.md` **before** planning. The weekly ig-audit/ig-viral/ig-plan and per-reel instagram-brands, ig-reel, motion-direction, aquakart-brand, voice-sync, ig-caption and video-qa outputs are required, not optional suggestions; product sales also use product-cinematography. Save actual evidence. Generate five hooks and require the selected spoken hook to start by 0.5 s and finish by 2 s with visual and text hooks on frame one. Run `template/prepublish.py` on the final master via the reel-style skill before any authorized MCP upload. Missing evidence, failed or unmeasured checks block publishing. Keep the existing 06:00/12:00 information and 18:00 sales schedule in Claude only. Drafts still require explicit approval to publish; standing authorization for the recurring workflow does not authorize new costs or destinations.

## Pipeline
1. Audit existing footage, product assets, source/renderer, output spec and rights; preserve validated working features. Do not invent product details.
2. Gather the original Aquakart logo and actual product imagery from the approved brand asset source (existing Aquakart MCP if available). Do not redraw a logo or guess product appearance.
3. Propose a storyboard via motion-direction. Select a distinct scene-format recipe and effect motifs from [scene formats](references/scene-formats.json) and [effects module](scripts/effect-presets.mjs). Do not cycle the same composition or effect mechanically.
4. Use technical-explainer or product-cinematography as appropriate, then kinetic-typography, premium-transitions and liquid-motion where appropriate. Animate only what helps comprehension.
5. Use voice-sync to create a word-level timed transcript from authorized narration. Generate new speech only via the approved TTS provider if explicitly authorized; never silently spend money. Pass every Aquakart script through the pronunciation dictionary in voice-sync's `narration/` folder (narration input only, never captions). Telugu primary, concise English subtitles; match the script to the actual topic.
6. Compose and render on CPU where feasible. Audit dependencies and licensing before enabling them. If eligible, use existing Remotion or install official Remotion skills via the upstream installer; otherwise use the project's existing deterministic renderer or an explicitly approved alternative. Never assume a GPU or a paid API.
7. Apply aquakart-brand as a separate persistent overlay after scene transitions. Run video-qa and render a draft MP4 and contact sheet. Report all actual tests and costs. Stop at draft/approval unless the user explicitly authorizes publishing.

## Design requirements
9:16 1080×1920, 30 fps default, duration 28–32 s unless brief differs. The problem is visible in the first frame and the hook is complete within 2 s, paced explanatory beats, variable framing, contrasting palettes with consistent brand accents. Clear hierarchy; captions never obscure diagrams. No synthetic claim about safety, savings, performance or the product. Keep original assets and reference provenance; no reproduction of another creator's layout or art. A single run must use no paid APIs without approval.

## Local reusable presets
Use the ES module as pure frame-based parameter evaluators: import { sampleEffect, effectIds, staggerProgress } from './scripts/effect-presets.mjs'; call sampleEffect(effectId, progress, options) with progress normalized from frame/duration. Returned style and data values are adapter inputs; map data fields (e.g. pathProgress, particleProgress, countProgress) to your own renderer's actual elements. Do not assume every effect fits every scene. Recipes are composition instructions, not complete templates. See [implementation guide](references/IMPLEMENTATION.md).
Inspect actual installed skill names before invoking others. No publish or scheduler change is implied by these skills.
