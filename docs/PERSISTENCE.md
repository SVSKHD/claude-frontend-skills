# Making skills survive a fresh session

## The mechanism

A Claude Code cloud session runs in a container that is built when the session
starts and reclaimed when it ends. The only thing that reliably runs on every
new container is the **environment's setup script**. Skills installed any other
way — by hand in a session, by a command you ran once — do not persist.

There are three layers, and only two of them survive:

| Layer | Path | Survives a new session? |
| --- | --- | --- |
| Account skills (claude.ai) | synced to `~/.claude/skills/synced/` | **Yes** — synced from your account |
| Plugin skills | `~/.claude/plugins/synced/` | **Yes** — synced from your account |
| Filesystem skills | `~/.claude/skills/<name>/` | **Only if the setup script reinstalls them** |

Every skill in this hub is the third kind.

## Per-environment, not per-account

This is the trap. The setup script belongs to **one environment**. An account
with three environments needs the script on each environment where the skills
are wanted. A session started on an environment without the script sees only
account-level and plugin skills.

Symptom: Claude reports that only your account-level design skills are
available, and none of the filesystem ones. The install was never lost — the
session is simply on a different environment.

## Procedure

1. Push this repository to GitHub.
2. Open `scripts/cloud-setup.sh` and set `HUB_REPO` to its URL:

   ```bash
   HUB_REPO="${HUB_REPO:-https://github.com/SVSKHD/claude-frontend-skills}"
   ```

3. In claude.ai: **Settings → Claude Code → Environments**.
4. For *each* environment you do design work in, open it and paste the whole
   script into **Setup script**. Save.
5. Start a **new** session on that environment (the script does not run in an
   already-running container).
6. In the new session, confirm:

   ```bash
   ls ~/.claude/skills | wc -l
   ~/.claude/skills/../../claude-frontend-skills/scripts/verify.sh   # if the hub is checked out
   ```

   Or just ask Claude which design skills it can see.

## Network requirements

The hub path needs `github.com` only. The upstream fallback additionally needs
`registry.npmjs.org` (for `npx skills` and `ui-ux-pro-max-cli`). Both are
reachable under the default "limited" network policy, which allows common
package registries and GitHub without listing them.

If an environment has a *restricted* allowlist that excludes these, the script
reports which step failed rather than failing silently.

## Private repository

If you keep the hub private, a cloud session's git proxy will not clone it
without credentials. Either make it public, or attach it to the environment's
repository list so sessions get read access, and clone it from the checkout
rather than over HTTPS.

## Verifying persistence properly

Presence of files is not proof. The check that matters is:

1. Start a genuinely new session on the target environment.
2. Ask Claude to list the design skills it can see, or run `verify.sh`.
3. Confirm a skill actually loads — invoke one by name and see it respond.

A skill directory can exist with valid frontmatter and still not be registered
if it was written after the session started. Claude reads the skill directory
at session start.
