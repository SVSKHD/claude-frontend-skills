# Uploading skills to your Claude account

Account-level ("custom") skills are stored on your Claude account and sync to
every session automatically, on any environment. For a skill you want
everywhere regardless of environment, this is the most durable route — more so
than a setup script, which is per-environment.

## Packages

`dist/skills/` holds one ZIP per skill. Each archive has the skill folder at
its root, so `SKILL.md` sits at `<skill-name>/SKILL.md` — the layout the
uploader expects.

```
dist/skills/premium-ui-ux.zip
  premium-ui-ux/SKILL.md
  premium-ui-ux/references/routing.md
  premium-ui-ux/references/conflicts.md
```

## How to upload

1. Go to **claude.ai → Settings → Capabilities → Skills**.
2. Choose **Upload skill** and pick a ZIP from `dist/skills/`.
3. Repeat per skill — uploads are one at a time.
4. Make sure each uploaded skill is **enabled** after upload.

Uploaded skills appear in sessions as account skills and are synced to
`~/.claude/skills/synced/`. They do not need a setup script.

## Size

Most packages are under 100 KB. Three are larger:

| Package | Size | Note |
| --- | --- | --- |
| `design-taste-frontend.zip` | 29 MB | full, with all licensed stand-in photography |
| `design-taste-frontend-LITE.zip` | 3.4 MB | same skill, raster images removed |
| `impeccable.zip` | 840 KB | includes the engine wrapper and reference set |
| `ui-ux-pro-max.zip` | 680 KB | includes the CSV search corpus |

If the full `design-taste-frontend` exceeds the upload limit, use the LITE
package and read `ASSETS-OMITTED.md` inside it — the reasoning, layout system,
copy registers, effects and browser gate all still work, but any step that
places a real photograph will not. For full fidelity, install that one skill
from the hub instead and keep the rest as account skills.

## Which route for which skill

| Skill | Suggested route | Why |
| --- | --- | --- |
| `premium-ui-ux` | account upload | small, wanted on every environment |
| the animation set, `fixing-*`, `baseline-ui`, framework skills | account upload | all small, no runtime dependencies |
| `ui-ux-pro-max` | either | needs `python3`, present in cloud containers |
| `impeccable` | setup script | fetches an engine binary on first run; easier to keep warm in a container |
| `design-taste-frontend` | setup script | 40 MB with assets |

## Verifying an upload

Uploading is not enabling, and enabling is not loading. After upload, start a
new session and confirm the skill is listed and responds when invoked by name.
