# Content growth setup

The hub keeps frontend skills and adds a curated, pinned content-production toolset. The existing 13 Instagram skills and video-production skills are unchanged.

## Install only what a session needs

```bash
./scripts/install.sh --profile motiondozze --dry-run
./scripts/install.sh --profile motiondozze
./scripts/verify.sh --profile motiondozze

./scripts/install.sh --profile aquakart --project
./scripts/verify.sh --dest "$PWD/.claude/skills" --profile aquakart

./scripts/install.sh --only yt-viral,yt-package,yt-retention,yt-seo,yt-audit
./scripts/verify.sh --only yt-viral,yt-package,yt-retention,yt-seo,yt-audit
```

Profiles: frontend, aquakart, motiondozze, instagram-growth, youtube-growth, seo-intelligence, video-production, legacy. Inspect scripts/profiles.json for exact names. Selectors intersect; required sibling skills (e.g. yt-script for yt-viral) are then added. Unknown names and empty intersections fail before installation. Installer preserves existing skills unless `--force` is explicitly given; do not use it to replace unrelated custom skills. Python 3 is required for selection and verification. Existing default manual install still selects the full inventory.

Cloud: the default `HUB_PROFILE=legacy` preserves the previous environment footprint; select `HUB_PROFILE=motiondozze` or another profile in the environment setup to restore only that set on new sessions. If an explicit profile cannot be restored from the hub, setup fails instead of installing unrelated upstreams. Marketplace plugin installation still exposes the full hub; use the standalone installer for selective installs.

## Orchestrate instead of duplicating services

Start with content-growth-engine. It coordinates ig-viral/yt-viral/outliers, reel-ideation and virality, yt-package/yt-seo, reel-scorecard/yt-retention, and youtube-seo/seo-audit. The YouTube voice template is [here](templates/youtube-voice.md): keep real brand-specific voice profiles private and select the correct one in each session. Use existing Studio tools, authorized API/export data, and approved auto-update workflow. No third-party publishing connector is installed or granted access; no trial reels or metadata updates are applied by this hub.

The adapted outliers script runs on local JSON only. Reel ideation and 72-hour scorecard use existing data exports. Human/approved agent review is required for any changes. Growth scores are heuristics; avoid promises of 10K followers. Distinguish competitor public observations from own private analytics, compare matched age and format, keep unknowns separate, and never download competitor footage/music or duplicate their scripts. Preserve the original post ID, metadata history and approval scope. Refer to the content-growth-engine references for old-post refresh gates, festivals, trends and experiments.

## Upstream choices

MIT-licensed payloads are pinned in manifest.json and NOTICE.md. Some instructions are adapted to rely on existing authorized sources rather than additional connectors. New entries are marked pinned-review; scripts/update.sh --check reports upstream drift, but do not automatically overwrite these entries. Review diffs, license, dependencies, and test before refreshing pins and rebuilding plugins.

Official [Remotion skills](https://github.com/remotion-dev/skills) remain direct upstream installs per VIDEO-PRODUCTION.md. [Remocn](https://github.com/Remocn/remocn) is an optional visual component integration, not a growth engine dependency. Review project/runtime license and registry packages before any explicit installation; prefer the existing Studio editor. [YouTube Research Skills](https://github.com/Mohcen56/ytb-research-skills) is deferred because its project-specific tools overlap with existing collectors; use the hub's outlier/YouTube tools instead. No new paid subscriptions are required.

## Verify after changes

```bash
./scripts/verify.sh --hub
./scripts/build-plugins.sh --check
```

Do not change live scheduler or deployed integrations as part of installing skills.
