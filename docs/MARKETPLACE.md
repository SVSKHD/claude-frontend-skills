# Installing as a plugin marketplace

This repository is a Claude plugin marketplace. Add it once and the whole design collection installs as one plugin.

- Marketplace name: `aqua-design` (`.claude-plugin/marketplace.json`)
- Plugin `aqua-design-skills`: all 61 skills, with `premium-ui-ux` for frontend, `aquakart-motion-studio` for video orchestration and `instagram-brands` for Instagram accounts
- Plugin `aqua-design-standards`: Claude Code and Cowork only. A `SessionStart` hook loads the design standards from `profile/CLAUDE.md`

## Install

### claude.ai chat, the Claude desktop app and Cowork

1. Open **Customize → Plugins**.
2. Choose **Add → Add marketplace**.
3. Enter `SVSKHD/claude-frontend-skills` or `https://github.com/SVSKHD/claude-frontend-skills`.
4. Add **Aqua Design Skills**. Add **Aqua Design Standards** too if you use Cowork or Claude Code.

A plugin added on claude.ai is saved to your account, so it also reaches Claude Code as a synced plugin the next time a session starts. Run `/reload-plugins` there or start Claude Code again.

### Claude Code (terminal, IDE, desktop Code tab)

```bash
claude plugin marketplace add SVSKHD/claude-frontend-skills
claude plugin install aqua-design-skills@aqua-design
claude plugin install aqua-design-standards@aqua-design   # optional
```

Inside a session: `/plugin marketplace add SVSKHD/claude-frontend-skills`, then `/plugin`.

### Upload fallback

When a marketplace can't be added, for example because your organization blocks personal marketplaces, upload the plugin as a file:

1. Run `./scripts/build-plugins.sh --zip`, or download `aqua-design-skills.zip` from the repository's releases.
2. Open **Customize → Plugins → Add → Upload plugin** and choose the ZIP.

The archive holds the plugin folder's contents, with one `.claude-plugin/plugin.json` at its root. That is the layout the uploader requires.

## What works where

| Capability | Chat (web, desktop, mobile) | Cowork | Claude Code |
| --- | --- | --- | --- |
| The 61 skills' instructions | Loads | Loads | Loads |
| `aqua-design-standards` SessionStart hook | Ignored | Loads | Loads |
| Skills that run bundled Python (`ui-ux-pro-max` search, `design-system`, `brand`, `design`, `ui-styling`, `banner-design`, `ig-reel`, `ig-caption`, `ig-human`, `ig-viral`, `instagram-brands`) | Only where code execution is on, and without network | Yes | Yes |
| Skills that need a real project and browser (`impeccable` detect CLI, `design-taste-frontend` browser gate, `fix-layout-shift`, `interrupt-ui`, `create-design-md` on a repo) | Instructions only; the browser and repo steps can't run | Yes, when the task runs on your computer | Yes |
| User-only skills (`review-animations`, `high-end-visual-design`, `minimalist-ui`, which set `disable-model-invocation: true`) | Not verified whether chat honours the flag | Not verified | Enforced: run them yourself as `/aqua-design-skills:review-animations` and so on |

"Claude Design" is not a separate plugin surface in Anthropic's documentation. Design artifacts are made in chat, so the chat column applies there. This has not been tested.

Claude Code-only material is kept out of the main plugin:

- the setup and install scripts (`scripts/`)
- the cloud environment setup script
- `profile/CLAUDE.md`. A `CLAUDE.md` inside a plugin is not loaded as context, so the standards ship as the hook plugin instead.

## Limits and known platform constraints

- **Size:** `aqua-design-skills` is about 48 MB in 1,950 files. claude.ai allows 5,000 files and 200 MB per plugin. `design-taste-frontend` alone is 40 MB of licensed stand-in photography.
- **Organization sync:** Team and Enterprise owners who sync a marketplace from organization settings need a **private** or internal repository. This repository is public, so it works through personal **Add marketplace** but not through organization sync, unless you mirror it privately.
- **Updates:** both plugins set `version`. Clients stay on a version until it changes, so bump `version` in both `plugin.json` files whenever the skills change.
- **Name collisions:** if the same skills are also installed in `~/.claude/skills` (by `cloud-setup.sh`) or uploaded as account skills, Claude Code lists both copies. Plugin skills are namespaced as `aqua-design-skills:<name>`. Pick one route per environment.
- **Hook shell:** the hook uses `cat`. On Windows, Claude Code needs Git Bash for it.

## Maintaining

The canonical skills stay in `skills/<category>/<name>/`, which `install.sh`, `verify.sh` and `cloud-setup.sh` use. The plugin folders are generated from them:

```bash
./scripts/build-plugins.sh          # regenerate plugins/ from skills/ and profile/
./scripts/build-plugins.sh --check  # fail if plugins/ is stale
./scripts/build-plugins.sh --zip    # also write dist/*.zip
claude plugin validate . --strict
```

Each plugin carries `LICENSE`, `NOTICE.md` and `licenses/`, so attribution travels with every copy.
