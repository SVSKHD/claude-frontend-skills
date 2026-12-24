# Environment setup — Default, Aquakart, astra-frontend

All three use the **same** script: `scripts/cloud-setup.sh`. `HUB_REPO` already
defaults to `https://github.com/SVSKHD/claude-frontend-skills`, so it needs no
editing. It is 99 lines, within the 100-line setup-script field limit.

## Status

| Environment | ID | Setup script | Action |
| --- | --- | --- | --- |
| **Default** | `env_01DNcpxqvutiavdVP9yccRHG` | **configured** | none — already saved |
| **Aquakart** | `env_01JCTK1zXGgzgchZAAuhL6hP` | missing | paste the script |
| **astra-frontend** | `env_01DW5pxx4ipWxKUigXeidT6n` | missing | paste the script |

Default was configured directly from a session running on it. The other two cannot
be edited from here — `update_environment` only edits the environment the current
session runs in — so they need the paste below.

## Procedure for Aquakart and astra-frontend

1. claude.ai → **Settings → Claude Code → Environments**.
2. Open the environment.
3. Paste the entire contents of `scripts/cloud-setup.sh` into **Setup script**. Save.
4. Start a **new** session on that environment. The script runs when a container is
   built fresh, never on a resume, so an already-running session will not pick it up.
5. In the new session, confirm:

   ```bash
   find ~/.claude/skills -maxdepth 2 -name SKILL.md | wc -l    # expect at least 60 after the hub update (other skills may coexist)
   ```

## Network requirements

| Path | Hosts needed | Allowed by the default "limited" policy? |
| --- | --- | --- |
| Hub (preferred) | `github.com` | yes |
| Upstream fallback | `github.com`, `registry.npmjs.org` | yes |
| Impeccable `help`/`update` | `impeccable.style` | **no** — blocked, and not needed |

`impeccable detect`, the functional path, works entirely offline once installed.
Only `impeccable help` and account sign-in reach `impeccable.style`.

Aquakart's network is **unrestricted**, so both paths work there.
astra-frontend allows `spasta.online` plus package registries, which covers both.

## Repository visibility

`SVSKHD/claude-frontend-skills` is **public**. That is what makes the hub path work:
a cloud session's git proxy serves anonymous reads of public repositories, so the
setup script clones with no credentials in any environment.

If you make it private, the hub clone will fail in every environment and the script
will silently fall back to installing from upstream — which works, but loses
`premium-ui-ux` (it exists only in the hub) and loses the pinned versions. If you
want it private, attach it to each environment's repository list instead.

## Why not rely on the upstream fallback

It refetches from five GitHub repositories and two npm packages on every container
build: slower, and it tracks upstream HEAD rather than the commits this collection
was verified against. Treat it as a safety net, not the plan.
