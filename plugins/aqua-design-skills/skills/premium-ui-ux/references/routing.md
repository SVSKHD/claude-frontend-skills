# Skill inventory this orchestrator routes to

34 specialist skills, installed at the user level (`~/.claude/skills/`).
"Invocation" says whether Claude can use the skill. `auto` means the harness may select it.
`user only` means upstream set `disable-model-invocation: true`: the Skill tool refuses it, so
only the user can run it, as a slash command.

| Skill | Category | Invocation | Upstream |
| --- | --- | --- | --- |
| `fixing-accessibility` | accessibility | auto | ibelick/skills |
| `animate` | animation | auto | emilkowalski/skills |
| `animation-vocabulary` | animation | auto | emilkowalski/skills |
| `apple-design` | animation | auto | emilkowalski/skills |
| `choreograph` | animation | auto | emilkowalski/skills |
| `emil-design-eng` | animation | auto | emilkowalski/skills |
| `find-animation-opportunities` | animation | auto | emilkowalski/skills |
| `gestures` | animation | auto | emilkowalski/skills |
| `improve-animations` | animation | auto | emilkowalski/skills |
| `interrupt-ui` | animation | auto | emilkowalski/skills |
| `remove-animations` | animation | auto | emilkowalski/skills |
| `review-animations` | animation | user only | emilkowalski/skills |
| `banner-design` | creative | auto | nextlevelbuilder/ui-ux-pro-max-skill |
| `design-system` | creative | auto | nextlevelbuilder/ui-ux-pro-max-skill |
| `slides` | creative | auto | nextlevelbuilder/ui-ux-pro-max-skill |
| `brand` | design | auto | nextlevelbuilder/ui-ux-pro-max-skill |
| `create-design-md` | design | auto | ibelick/skills |
| `design` | design | auto | nextlevelbuilder/ui-ux-pro-max-skill |
| `design-taste-frontend` | design | auto | Leonxlnx/taste-skill |
| `high-end-visual-design` | design | user only | Leonxlnx/taste-skill-classics |
| `minimalist-ui` | design | user only | Leonxlnx/taste-skill-classics |
| `fixing-metadata` | frontend | auto | ibelick/skills |
| `pinia` | frontend | auto | antfu/skills |
| `vite` | frontend | auto | antfu/skills |
| `vitest` | frontend | auto | antfu/skills |
| `vue` | frontend | auto | antfu/skills |
| `animation-performance` | performance | auto | emilkowalski/skills |
| `fix-layout-shift` | performance | auto | emilkowalski/skills |
| `fixing-motion-performance` | performance | auto | ibelick/skills |
| `baseline-ui` | ui-ux | auto | ibelick/skills |
| `impeccable` | ui-ux | auto | pbakaus/impeccable |
| `improve-ui` | ui-ux | auto | ibelick/skills |
| `ui-styling` | ui-ux | auto | nextlevelbuilder/ui-ux-pro-max-skill |
| `ui-ux-pro-max` | ui-ux | auto | nextlevelbuilder/ui-ux-pro-max-skill |

## Reading the categories

- **design** — visual direction and art direction. Pick *one* lead, not several.
- **ui-ux** — structure, hierarchy, tokens, audit. `impeccable` and `ui-ux-pro-max` are the
  two heavyweights; `improve-ui` is a read-only planner that writes work for other agents.
- **animation** — one craft-bar skill (`emil-design-eng`), one auditor
  (`improve-animations`), one opportunity finder, one subtractive skill
  (`remove-animations`), and four builders by interaction type. The critique skill
  (`review-animations`) is user-only — ask for it, you cannot run it.
- **accessibility / performance** — these outrank everything above them. Run them after the
  look is settled but before the final polish, and treat their findings as blocking.
- **frontend** — stack correctness. Use the project's actual stack only.
- **creative** — deliverable formats (slides, banners) and the token architecture
  (`design-system`).

## Planners vs. builders

Three skills produce plans rather than edits: `improve-ui`, `improve-animations`,
`find-animation-opportunities`. They are the cheapest way to scope a large audit — run one,
read its plan, then dispatch the actual edits. Do not run a planner and then also redo its
analysis yourself.
