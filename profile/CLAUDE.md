# Design standards (user-level)

## Design review pipeline
For substantial frontend design work: 1) understand the product, 2) review existing
screens, 3) visual direction via `design-taste-frontend`, 4) UX and tokens via
`ui-ux-pro-max` + `design-system`, 5) composition via `impeccable`, 6) motion via
`emil-design-eng`/`animate`/`choreograph`/`gestures`/`interrupt-ui`, 7) framework
check via `vue`/`pinia`/`vite` (or the project's actual framework), 8) accessibility
and responsive via `fixing-accessibility`/`baseline-ui`, 9) performance via
`animation-performance`/`fixing-motion-performance`/`fix-layout-shift`, 10) final
`unslop` pass, 11) verify in a real browser at real viewport sizes.
Do not apply every skill to every component. Small changes skip to the relevant steps.

### Resolving conflicting recommendations
Precedence, highest first: accessibility > performance > framework correctness > UX >
responsive > design-system consistency > art direction > motion > polish > anti-slop.
Break ties in favour of the product's existing design language. Never replace the
technology stack to satisfy a skill written for another one; translate the advice.

## Design direction for my applications
Preserve: premium liquid-glass surfaces and refined translucency; minimal and floating
navigation; floating drawers and contextual panels; subtle 3D depth; clean typography;
excellent information hierarchy; natural animation with reduced-motion support; desktop
and mobile responsiveness; accessible contrast; minimal decoration.
Avoid: excessive glass (layered blur on scrolling or animating surfaces especially);
generic gradients, purple/indigo defaults, glow, gradient text; unnecessary cards;
oversized type; excessive corner rounding; animation that compromises usability.
Measure contrast on translucent surfaces against the actual composited background.

## Scope discipline
When auditing or improving an existing app, preserve all existing features, routes,
functionality, components and backend integrations. Improve in place; never redesign
from scratch, and never change behaviour while changing appearance.

## Video production
For reels, product explainers and social promos use `aquakart-motion-studio`, not the
frontend orchestration skill. Start with approved brand/product assets and factual
storyboard, use deterministic frame-based animation and narration-timed captions,
then verify the original Aquakart logo across the full composition and inspect the
rendered video. Preserve the existing renderer when feasible. No paid providers,
unapproved voice cloning or publishing by default. Ask for missing original
assets or approvals. Prefer CPU-compatible workflows and verified licenses.

For every Aquakart reel, greeting, post, cover or promotional image, invoke `aquakart-content-framework` first and do not schedule anything before its content record passes. For owner-authorized recurring Aquakart reels, route through `aquakart-motion-studio` and `aquakart-reel-style/references/automated-workflow.md`. Require the weekly Instagram review/plan and daily hook, production, captions and QA evidence. Run the reel-style `template/prepublish.py` gate before any automatic MCP upload. No new CRM recurring schedules; incomplete runs stop and report the blocker. Do not reinterpret standing scheduling consent as approval of new costs or providers.
