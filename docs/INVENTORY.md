# Verified skill inventory

35 skills. Every row below was verified by `scripts/verify.sh`, which checks
SKILL.md presence, frontmatter parse and required fields, name/manifest agreement,
supporting-file count, symlink resolution and declared dependencies.

Result at generation time: **OK=35  WARN=0  FAIL=0**.

| Skill | Category | Upstream | Commit | Licence | Invocation | Dependencies | Verified |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `fixing-accessibility` | accessibility | ibelick/skills | `9cbc21ecaadc` | MIT | auto | — | OK |
| `animate` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `animation-vocabulary` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `apple-design` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `choreograph` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `emil-design-eng` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `find-animation-opportunities` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `gestures` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `improve-animations` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `interrupt-ui` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `remove-animations` | animation | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `review-animations` | animation | emilkowalski/skills | `8660acef2380` | MIT | user only | — | OK |
| `banner-design` | creative | nextlevelbuilder/ui-ux-pro-max-skill | `dc798091282c` | MIT | auto | — | OK |
| `design-system` | creative | nextlevelbuilder/ui-ux-pro-max-skill | `dc798091282c` | MIT | auto | — | OK |
| `slides` | creative | nextlevelbuilder/ui-ux-pro-max-skill | `dc798091282c` | MIT | auto | — | OK |
| `brand` | design | nextlevelbuilder/ui-ux-pro-max-skill | `dc798091282c` | MIT | auto | — | OK |
| `create-design-md` | design | ibelick/skills | `9cbc21ecaadc` | MIT | auto | — | OK |
| `design` | design | nextlevelbuilder/ui-ux-pro-max-skill | `dc798091282c` | MIT | auto | — | OK |
| `design-taste-frontend` | design | Leonxlnx/taste-skill | `952435f63ace` | MIT | auto | chromium | OK |
| `high-end-visual-design` | design | Leonxlnx/taste-skill-classics | `5e08c9383dc4` | MIT | user only | — | OK |
| `minimalist-ui` | design | Leonxlnx/taste-skill-classics | `5e08c9383dc4` | MIT | user only | — | OK |
| `fixing-metadata` | frontend | ibelick/skills | `9cbc21ecaadc` | MIT | auto | — | OK |
| `pinia` | frontend | antfu/skills | `816b8d1a39fb` | MIT | auto | — | OK |
| `vite` | frontend | antfu/skills | `816b8d1a39fb` | MIT | auto | — | OK |
| `vitest` | frontend | antfu/skills | `816b8d1a39fb` | MIT | auto | — | OK |
| `vue` | frontend | antfu/skills | `816b8d1a39fb` | MIT | auto | — | OK |
| `animation-performance` | performance | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `fix-layout-shift` | performance | emilkowalski/skills | `8660acef2380` | MIT | auto | — | OK |
| `fixing-motion-performance` | performance | ibelick/skills | `9cbc21ecaadc` | MIT | auto | — | OK |
| `baseline-ui` | ui-ux | ibelick/skills | `9cbc21ecaadc` | MIT | auto | — | OK |
| `impeccable` | ui-ux | pbakaus/impeccable | `f62fb6983478` | Apache-2.0 | auto | node; chromium; impeccable engine binary, downloaded from GitHub releases on first run | OK |
| `improve-ui` | ui-ux | ibelick/skills | `9cbc21ecaadc` | MIT | auto | — | OK |
| `premium-ui-ux` | ui-ux | (this repository) | `—` | MIT | auto | — | OK |
| `ui-styling` | ui-ux | nextlevelbuilder/ui-ux-pro-max-skill | `dc798091282c` | MIT | auto | — | OK |
| `ui-ux-pro-max` | ui-ux | nextlevelbuilder/ui-ux-pro-max-skill | `dc798091282c` | MIT | auto | python3 >= 3.9 | OK |

`premium-ui-ux` is authored in this repository, not vendored, so it has no upstream commit.

## Reconciling the 34 / 36 / 37 counts

Earlier sessions reported three different totals. All three were counting
different things, and none of them was wrong:

| Count | What it counted |
| --- | --- |
| **34** | The design skills installed from the seven upstream repositories into `~/.claude/skills/`. This is the real upstream inventory. |
| **36** | Those 34 plus the two account-level design skills, `unslop` and `frontend-design`, which arrive from the Claude account rather than the filesystem. |
| **37** | Those 36 plus `session-start-hook`, which sits in `~/.claude/skills/` but ships with the Claude Code container — it is not part of this collection. |

The authoritative figure is **34 vendored + 1 authored here = 35**.

Counted at the directory level, `~/.claude/skills/` currently holds 36 entries:
the 35 in this hub, plus `session-start-hook` (container-provided).

## Invocation: the three user-only skills

`review-animations`, `high-end-visual-design` and `minimalist-ui` carry
`disable-model-invocation: true` in their upstream frontmatter.

**Verified by attempting it:** the Skill tool refuses them outright —

> Skill review-animations cannot be used with Skill tool due to disable-model-invocation.
> Ask the user to run /review-animations themselves.

So Claude cannot run these three at all, automatically *or* when explicitly told to by name.
They are reserved for the user as slash commands. This is correct upstream behaviour, not
breakage, and it means any count taken from Claude's auto-listed skills is three short of the
directory count.

## Where the vendored copies came from

27 of the 34 vendored skills are **byte-identical** to their upstream repository at
the commit recorded above, confirmed by recursive diff — including all 13 from
`emilkowalski/skills`, all 6 from `ibelick/skills`, all 4 from `antfu/skills`, all 3
from the taste-skill repositories, and `impeccable`.

The 7 `ui-ux-pro-max` family skills differ from the recorded commit because they were
installed through the upstream's own `ui-ux-pro-max-cli` (npm, v2.15.0), which is the
documented route and lags the GitHub HEAD. The installed corpus has 22 stacks; HEAD has 23
(it adds `pyside6-qss`). Not drift or corruption — a pinned upstream release.

## Dependency status

| Dependency | Needed by | Status in a cloud container |
| --- | --- | --- |
| `python3` (>= 3.9) | `ui-ux-pro-max` search corpus | present (3.13) |
| `node` | `impeccable` CLI | present (22.x) |
| chromium | `design-taste-frontend` checker, `impeccable live` | present at `/opt/pw-browsers/chromium` |
| impeccable engine binary | `impeccable` detect/live | fetched from GitHub releases on first run |

## Functional checks performed

Beyond file presence:

- `ui-ux-pro-max`: ran `scripts/search.py "crm dashboard" -d style` and got real
  results from `styles.csv`; confirmed the corpus matches the counts its SKILL.md
  advertises (192 palettes, 74 type pairings, 119 UX guidelines, 105 icons, 25 chart
  types, 22 stacks).
- `impeccable`: ran `scripts/impeccable --help`; the CLI responds and lists its commands.
- `premium-ui-ux`: registered live by the harness during this session, which is the
  invocation path working end to end.
- Installer: verified idempotent across three runs, and verified that it preserves
  both a pre-existing hub-owned skill and an unrelated foreign skill.
- Persistence: `scripts/cloud-setup.sh` run against a clean `HOME` installed all
  35 skills from a hub clone, and `verify.sh` passed 35/35 on the result.

## Video-production extension — 2026-12-24

The original 35-skill inventory above is historical. That release brought the hub to 46 (35 existing + 11 local video skills). The 11 additions are:

- `animated-infographics` — local / MIT / model-invocable
- `aquakart-brand` — local / MIT / model-invocable
- `aquakart-motion-studio` — local / MIT / model-invocable
- `aquakart-content-framework` — local / MIT / model-invocable
- `aquakart-reel-style` — local / MIT / model-invocable
- `kinetic-typography` — local / MIT / model-invocable
- `liquid-motion` — local / MIT / model-invocable
- `motion-direction` — local / MIT / model-invocable
- `premium-transitions` — local / MIT / model-invocable
- `product-cinematography` — local / MIT / model-invocable
- `technical-explainer` — local / MIT / model-invocable
- `video-qa` — local / MIT / model-invocable
- `voice-sync` — local / MIT / model-invocable

Run `bash scripts/verify.sh --hub --category video-production` for the new subset; run the full verifier in a clean cloned checkout. The official Remotion skills are installed separately and not counted in the hub.

## Instagram extension — 2026-12-24

The hub count is now 60. The `instagram` category adds 14:

- 13 `ig-*` skills from `Jakeschincariol/instagram-agent-skill` at `d03c56bb598b`, MIT, unmodified (compared by directory diff)
- `instagram-brands` — local / MIT / model-invocable

Run `bash scripts/verify.sh --hub --category instagram` for this subset.
