# claude-frontend-skills

A pinned, verified collection of **84 UI/UX, frontend, video-production, Instagram, YouTube, SEO and content growth skills** for Claude Code,
with an idempotent installer so a fresh cloud session can restore them in one step.

Updated with the pinned content-growth extension.

## Why this exists

Claude Code cloud sessions run in ephemeral containers. Anything written into
`~/.claude/skills` during a session is gone when the container is reclaimed.
Skills therefore have to be reinstalled by the **environment's setup script**,
which runs each time a container is built — not by a one-off install.

This repository is the durable source that script installs from.

## Install as a plugin (recommended)

This repository is a Claude plugin marketplace named `aqua-design`.

- **claude.ai, desktop and Cowork:** Customize → Plugins → Add → Add marketplace → `SVSKHD/claude-frontend-skills`, then add **Aqua Design Skills**.
- **Claude Code:** `claude plugin marketplace add SVSKHD/claude-frontend-skills && claude plugin install aqua-design-skills@aqua-design`

What works on which surface, the upload-ZIP fallback and the limits are in `docs/MARKETPLACE.md`.

## Quick start (install script)

```bash
git clone https://github.com/SVSKHD/claude-frontend-skills
cd claude-frontend-skills
./scripts/install.sh          # into ~/.claude/skills
./scripts/verify.sh           # confirm all installed skills
```

Then restart Claude Code so it re-reads the skill directory.

## Contents

### `skills/design/` — 6 skills

| Skill | Licence | Upstream |
| --- | --- | --- |
| `brand` | MIT | nextlevelbuilder/ui-ux-pro-max-skill |
| `create-design-md` | MIT | ibelick/skills |
| `design` | MIT | nextlevelbuilder/ui-ux-pro-max-skill |
| `design-taste-frontend` | MIT | Leonxlnx/taste-skill |
| `high-end-visual-design` *(user only)* | MIT | Leonxlnx/taste-skill-classics |
| `minimalist-ui` *(user only)* | MIT | Leonxlnx/taste-skill-classics |

### `skills/ui-ux/` — 6 skills

| Skill | Licence | Upstream |
| --- | --- | --- |
| `baseline-ui` | MIT | ibelick/skills |
| `impeccable` | Apache-2.0 | pbakaus/impeccable |
| `improve-ui` | MIT | ibelick/skills |
| `premium-ui-ux` | MIT | (this repository) |
| `ui-styling` | MIT | nextlevelbuilder/ui-ux-pro-max-skill |
| `ui-ux-pro-max` | MIT | nextlevelbuilder/ui-ux-pro-max-skill |

### `skills/animation/` — 11 skills

| Skill | Licence | Upstream |
| --- | --- | --- |
| `animate` | MIT | emilkowalski/skills |
| `animation-vocabulary` | MIT | emilkowalski/skills |
| `apple-design` | MIT | emilkowalski/skills |
| `choreograph` | MIT | emilkowalski/skills |
| `emil-design-eng` | MIT | emilkowalski/skills |
| `find-animation-opportunities` | MIT | emilkowalski/skills |
| `gestures` | MIT | emilkowalski/skills |
| `improve-animations` | MIT | emilkowalski/skills |
| `interrupt-ui` | MIT | emilkowalski/skills |
| `remove-animations` | MIT | emilkowalski/skills |
| `review-animations` *(user only)* | MIT | emilkowalski/skills |

### `skills/accessibility/` — 1 skills

| Skill | Licence | Upstream |
| --- | --- | --- |
| `fixing-accessibility` | MIT | ibelick/skills |

### `skills/performance/` — 3 skills

| Skill | Licence | Upstream |
| --- | --- | --- |
| `animation-performance` | MIT | emilkowalski/skills |
| `fix-layout-shift` | MIT | emilkowalski/skills |
| `fixing-motion-performance` | MIT | ibelick/skills |

### `skills/frontend/` — 5 skills

| Skill | Licence | Upstream |
| --- | --- | --- |
| `fixing-metadata` | MIT | ibelick/skills |
| `pinia` | MIT | antfu/skills |
| `vite` | MIT | antfu/skills |
| `vitest` | MIT | antfu/skills |
| `vue` | MIT | antfu/skills |

### `skills/creative/` — 3 skills

| Skill | Licence | Upstream |
| --- | --- | --- |
| `banner-design` | MIT | nextlevelbuilder/ui-ux-pro-max-skill |
| `design-system` | MIT | nextlevelbuilder/ui-ux-pro-max-skill |
| `slides` | MIT | nextlevelbuilder/ui-ux-pro-max-skill |

`*(user only)*` marks skills whose upstream sets `disable-model-invocation: true`. The Skill
tool **refuses** these, so Claude cannot run them even when told to by name. Run them yourself
as slash commands: `/review-animations`, `/high-end-visual-design`, `/minimalist-ui`.


### `skills/video-production/` — 13 local skills

| Skill | Purpose |
| --- | --- |
| `animated-infographics` | Create accurate animated comparisons, charts, counters, step diagrams, grids and metric callouts for ads and educational videos. |
| `aquakart-brand` | Apply the original Aquakart logo, verified brand palette and website consistently on every frame of reels and every approved social post. |
| `aquakart-content-framework` | The permanent quality framework for every piece of Aquakart content (reel, greeting or festival reel, static post, carousel, cover, promotional creative). Use it FIRST, before the other Aquakart, video, design or ig-* skills. It says which skills each format needs, what those skills mean for video and social images, the story structure, the eleven quality checks, and the content record that must pass before anything is scheduled. |
| `aquakart-motion-studio` | Plan, create, review and render original premium short-form product, sales and educational videos for Aquakart. Route video projects through the appropriate motion, caption, brand and QA skills. |
| `aquakart-reel-style` | Aquakart's mandatory luxury reel production standards (28-32 s, problem visible in the first two seconds, cinematic emerald/champagne/ivory look, varied motivated transitions, word-synced Telugu captions with English subtitles, original logo on every frame, approved AI Awaaz narrators with a pronunciation dictionary, retention and QA gates, SEO templates for Instagram, Threads and YouTube). Use with aquakart-motion-studio for softener, sand filter, iron filter, RO purifier and other Aquakart water-treatment reels. |
| `kinetic-typography` | Create readable, timed Telugu and English animated typography, text reveals, stagger, keyword emphasis and karaoke captions for video. |
| `liquid-motion` | Animate simplified water flow, droplets, ripples, liquid masks, streams and particle motion in educational water treatment reels. |
| `motion-direction` | Storyboard short-form video with editorial motion graphics, intentional shot composition, pacing, varied layouts and visual continuity. Use for original reels, shorts, product promos and education. |
| `premium-transitions` | Implement purposeful smooth video transitions including masked wipes, liquid reveals, squash and stretch, momentum cuts and match transitions with frame-based motion. |
| `product-cinematography` | Create premium short-form product reveals with actual product assets, editorial lighting, parallax, macro crops, comparison and calls to action. |
| `technical-explainer` | Animate technically accurate cutaways, water treatment diagrams, flow paths, filtration and ion exchange for short educational videos. |
| `video-qa` | Check rendered short-form video quality, logo coverage, typography, factual claims, duration, resolution, audio and scene continuity before publishing. |
| `voice-sync` | Synchronize Telugu or English narration, visual beats and word-level captions; prepare audio assets without unauthorized paid generation. |

See [Video production setup](docs/VIDEO-PRODUCTION.md) for clean install, direct upstream Remotion skill installation, effect presets, and testing.

### `skills/instagram/` — 14 skills

All MIT. These write drafts; none of them posts to Instagram.

| Skill | Upstream | Purpose |
| --- | --- | --- |
| `ig-audit` | Jakeschincariol/instagram-agent-skill | Post-mortem on what the user has already posted - which reels actually worked, why, and what to stop making. |
| `ig-caption` | Jakeschincariol/instagram-agent-skill | Write the Instagram caption - the line that survives the "... more" cut, the body, the single ask, the search terms and the three hashtags - and lint it before it goes out. |
| `ig-carousel` | Jakeschincariol/instagram-agent-skill | Build an Instagram carousel - the cover that earns the swipe, slide-by-slide copy, and the 1080x1350 files to upload. |
| `ig-comment` | Jakeschincariol/instagram-agent-skill | Write comments on other people's Instagram posts and reels that read as a person with an opinion, not a bot. |
| `ig-dm` | Jakeschincariol/instagram-agent-skill | Write Instagram DMs that get replies - the keyword delivery, the first message to someone who engaged, the collab pitch, and the two follow-ups. |
| `ig-human` | Jakeschincariol/instagram-agent-skill | Strip the machine fingerprint out of any draft - em dashes, AI slop words, invisible watermark characters - and score it against a five-check detection panel before it goes out. |
| `ig-plan` | Jakeschincariol/instagram-agent-skill | Build the week on Instagram - what to post, which format, when, and who to engage with. |
| `ig-profile` | Jakeschincariol/instagram-agent-skill | Score an Instagram profile out of 100 against a 12-part rubric and rewrite the parts that lose points - name field, bio, link, highlights, pinned three, grid. |
| `ig-reel` | Jakeschincariol/instagram-agent-skill | Write an Instagram Reel from a raw idea - hook options off 26 formulas, the spoken script, the on-screen text, and a timed beat sheet - in the user's own voice and scored before they shoot it. |
| `ig-reply` | Jakeschincariol/instagram-agent-skill | Handle the comments under the user's own reels and posts - draft replies to the ones worth answering, sorted by which ones are. |
| `ig-repurpose` | Jakeschincariol/instagram-agent-skill | Turn one long asset - a YouTube video, podcast, livestream, newsletter, blog post or client call - into a week of reels and carousels. |
| `ig-story` | Jakeschincariol/instagram-agent-skill | Write the day's Instagram Stories - the frame-by-frame sequence, which stickers to use where, and the one that moves people into the DMs. |
| `ig-viral` | Jakeschincariol/instagram-agent-skill | Go and find the reels that are actually working right now in the user's niche, rank them by how far each beat its own account, name the hook formula each one used, and turn that into a swipe file they can shoot from. |
| `instagram-brands` | (this repository) | Brand profiles for the Instagram Agent plugin (ig-reel, ig-caption, ig-human, ig-audit, ig-plan and the other ig-* skills). Use BEFORE any ig-* skill when working for Aquakart or another managed Instagram account, when switching or adding an Instagram account, or when running ig-* tools on Telugu text. |

See [Instagram skills](docs/INSTAGRAM.md) for multi-account profiles, Telugu text, and using the upstream plugin instead.

## Content growth and YouTube extension — 22 additional skills

- **YouTube (11):** yt-script, yt-package, yt-retention, yt-viral, yt-seo, yt-audit, yt-edit, yt-comment, yt-plan, yt-shorts, yt-chapters.
- **Growth (9):** content-growth-engine, virality, outliers, viral-reel-playbook, reel-ideation, reel-scorecard, ab-testing, content-strategy, social.
- **SEO (2):** youtube-seo, seo-audit.

Use the new profiles rather than loading the entire hub for a brand-specific job. See [Content growth setup](docs/CONTENT-GROWTH.md) for data/approval boundaries, dependency resolution and upstream details.

## Scripts

| Script | What it does |
| --- | --- |
| `scripts/install.sh` | Installs skills. Idempotent; **never overwrites an existing skill** unless `--force`. Skills not in this hub are never touched. |
| `scripts/verify.sh` | Checks SKILL.md, frontmatter validity, name match, supporting files, symlink resolution and declared dependencies. Exits non-zero on failure. |
| `scripts/update.sh` | Re-clones each upstream, reports drift, refreshes vendored copies. `--check` reports without changing anything. |
| `scripts/build-plugins.sh` | Regenerates `plugins/` (the marketplace's plugin folders) from `skills/` and `profile/`. `--check` fails when they are stale; `--zip` writes upload ZIPs to `dist/`. |
| `scripts/cloud-setup.sh` | The environment setup script. Installs from this hub, falling back to direct upstream if the hub is unreachable. |

### install.sh options

```
--project            install into ./.claude/skills instead of ~/.claude/skills
--dest DIR           explicit destination
--only a,b,c         subset by skill directory name
--category ui-ux,animation
--profile motiondozze  named skill subset (also supported by verify.sh)
--force              replace skills this hub owns (still never touches others)
--link               symlink instead of copy (for local development)
--dry-run            print what would happen
```

## Persistence

Installing into a running container is temporary. To make skills survive, put
`scripts/cloud-setup.sh` in the **environment's setup script** field:

> claude.ai → Settings → Claude Code → Environments → *(the environment)* → Setup script

Set `HUB_REPO` at the top of the script to this repository's URL. See
`docs/PERSISTENCE.md` for the full procedure and the per-environment checklist.

## Account-level skills

`dist/skills/*.zip` holds one upload-ready archive per skill, each with
`SKILL.md` at the archive root. See `docs/ACCOUNT-UPLOAD.md`.

## Licensing

Every upstream is MIT or Apache-2.0; redistribution is permitted with
attribution. Full licence texts are in `licenses/`, per-upstream attribution
and commit pins in `NOTICE.md`. The hub's own files are MIT (`LICENSE`).

## Verification

`manifest.json` records, for every skill: its real name, category, upstream
repository and commit, licence and copyright holder, declared dependencies,
file count and byte size, and whether Claude may invoke it automatically.
