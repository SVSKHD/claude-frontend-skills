# NOTICE — third-party attribution

claude-frontend-skills redistributes skills authored by other people. Every redistributed upstream
is MIT or Apache-2.0 licensed, which permits redistribution provided the
copyright notice and licence text travel with the copy. The full licence text
for each upstream is in `licenses/`.

The hub's own contribution — `scripts/`, `manifest.json`, the documentation and
the `premium-ui-ux` skill the `instagram-brands` skill and the original `video-production` skills — is MIT licensed; see `LICENSE`.

---

## Leonxlnx/taste-skill

- Upstream: https://github.com/Leonxlnx/taste-skill
- Licence: **MIT** — full text in `licenses/taste-skill.LICENSE`
- Copyright (c) Leonxlnx
- Vendored at commit: `952435f63acece7d2fcb4b4d3c1786c1c43603e0`
- Skills redistributed here (1): `design-taste-frontend`

## Leonxlnx/taste-skill-classics

- Upstream: https://github.com/Leonxlnx/taste-skill-classics
- Licence: **MIT** — full text in `licenses/taste-skill-classics.LICENSE`
- Copyright (c) Leonxlnx
- Vendored at commit: `5e08c9383dc4ad7fc0df70e1ac8cfa09ec356305`
- Skills redistributed here (2): `high-end-visual-design`, `minimalist-ui`

## emilkowalski/skills

- Upstream: https://github.com/emilkowalski/skills
- Licence: **MIT** — full text in `licenses/emilkowalski-skills.LICENSE`
- Copyright (c) Emil Kowalski
- Vendored at commit: `8660acef2380863cd8a6f40febd208e4f396d0d2`
- Skills redistributed here (13): `animate`, `animation-performance`, `animation-vocabulary`, `apple-design`, `choreograph`, `emil-design-eng`, `find-animation-opportunities`, `fix-layout-shift`, `gestures`, `improve-animations`, `interrupt-ui`, `remove-animations`, `review-animations`

## ibelick/skills

- Upstream: https://github.com/ibelick/skills
- Licence: **MIT** — full text in `licenses/ibelick-skills.LICENSE`
- Copyright (c) Julien Thibeaut
- Vendored at commit: `9cbc21ecaadc099e4ba6478b051b615cbe9d066a`
- Skills redistributed here (6): `baseline-ui`, `create-design-md`, `fixing-accessibility`, `fixing-metadata`, `fixing-motion-performance`, `improve-ui`

## antfu/skills

- Upstream: https://github.com/antfu/skills
- Licence: **MIT** — full text in `licenses/antfu-skills.LICENSE`
- Copyright (c) Anthony Fu
- Vendored at commit: `816b8d1a39fb785ebfc3a4f37fa0f3eab759e2eb`
- Skills redistributed here (4): `pinia`, `vite`, `vitest`, `vue`

## pbakaus/impeccable

- Upstream: https://github.com/pbakaus/impeccable
- Licence: **Apache-2.0** — full text in `licenses/impeccable.LICENSE`
- Copyright (c) Paul Bakaus
- Vendored at commit: `f62fb69834780a3794a15656a1121ed51e915c05`
- Skills redistributed here (1): `impeccable`

## nextlevelbuilder/ui-ux-pro-max-skill

- Upstream: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Licence: **MIT** — full text in `licenses/ui-ux-pro-max.LICENSE`
- Copyright (c) Next Level Builder
- Vendored at commit: `dc798091282c826f85948d65968ac75492e62b9d`
- Skills redistributed here (7): `banner-design`, `brand`, `design`, `design-system`, `slides`, `ui-styling`, `ui-ux-pro-max`

## Jakeschincariol/instagram-agent-skill

- Upstream: https://github.com/Jakeschincariol/instagram-agent-skill
- Licence: **MIT** — full text in `licenses/instagram-agent.LICENSE`
- Copyright (c) Jake Schincariol
- Vendored at commit: `d03c56bb598be770c60b201f94237e5d1a4268a6`
- Skills redistributed here (13, unmodified): `ig-audit`, `ig-caption`, `ig-carousel`, `ig-comment`, `ig-dm`, `ig-human`, `ig-plan`, `ig-profile`, `ig-reel`, `ig-reply`, `ig-repurpose`, `ig-story`, `ig-viral`

---

## Note on impeccable

`impeccable` is Apache-2.0. Section 4 of that licence requires that recipients
receive a copy of the licence and that modified files are marked as changed.
The vendored copy is **unmodified** — it is byte-identical to
`pbakaus/impeccable` at the commit recorded above, verified by directory diff.
Its README notes that Impeccable began from Anthropic's `frontend-design` skill.

## Note on ui-ux-pro-max

The seven `ui-ux-pro-max` family skills were installed through the upstream's
own `ui-ux-pro-max-cli` (npm, MIT, v2.15.0) rather than copied from the GitHub
repository. The npm release lags the repository HEAD recorded above, so the
vendored files differ from that commit. This is the upstream's documented
installation route and the version actually in service.

## Video production upstream integration

The official Remotion Agent Skills are not redistributed here. Install them directly from https://github.com/remotion-dev/skills using its documented installer. Review the Remotion runtime license independently before rendering commercially. The original effect evaluators and scene recipes in this hub are MIT-licensed.

## Content growth extension — pinned and reviewed

- **Jakeschincariol/youtube-agent-skill** — MIT, Copyright notice in `licenses/youtube-agent.LICENSE`. Commit `a2feb2104981a375ffd4f87ee04f4f5344ac43c6`. Skills: `yt-audit`, `yt-chapters`, `yt-comment`, `yt-edit`, `yt-package`, `yt-plan`, `yt-retention`, `yt-script`, `yt-seo`, `yt-shorts`, `yt-viral`.
- **Ootto-AI/claude-virality-skill** — MIT, Copyright notice in `licenses/ootto-virality.LICENSE`. Commit `542ed54b2c3684597157d8d91b79d3ae7ec2e137`. Skills: `virality`.
- **chris-jk/claude-outliers** — MIT, Copyright notice in `licenses/claude-outliers.LICENSE`. Commit `6ab4941449aece56b7266e93b5bf22123ec28fcd`. Skills: `outliers` (hub adaptation).
- **s77sh/viral-reel-playbook** — MIT, Copyright notice in `licenses/viral-reel-playbook.LICENSE`. Commit `9f67857d5939b5b9c704e1b077698155c6a2d360`. Skills: `viral-reel-playbook` (hub adaptation).
- **jsath/claude-skills** — MIT, Copyright notice in `licenses/johann-skills.LICENSE`. Commit `df90df6e04e65110b9b6e7a3445fde91660bc8df`. Skills: `reel-ideation` (hub adaptation), `reel-scorecard` (hub adaptation), `youtube-seo`.
- **coreyhaines31/marketingskills** — MIT, Copyright notice in `licenses/marketingskills.LICENSE`. Commit `47035bbd89c1b472dc54c011189d234d68e9c234`. Skills: `ab-testing`, `content-strategy`, `social`, `seo-audit`.

Hub adaptations use authorized exports in place of external connectors/scrapers, omit a sample image, and preserve attribution. All new upstream entries require review before updating; the generic content-growth-engine is locally authored. Official Remotion and Remocn remain explicit optional upstream integrations; check runtime licensing and dependency permissions.
