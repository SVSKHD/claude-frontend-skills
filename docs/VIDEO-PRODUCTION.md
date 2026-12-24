# Aquakart Motion Studio: Claude Code installation

The hub has 46 skills: the existing 35 and 11 new, original, model-invocable
video-production skills. The existing installer preserves unrelated and already
installed skills unless you explicitly request replacement.

## Install in Claude Code

From a clean checkout of the reviewed hub version:

```bash
bash scripts/install.sh --category video-production
bash scripts/verify.sh --category video-production
bash scripts/verify.sh --hub --category video-production
node --test skills/video-production/aquakart-motion-studio/scripts/effect-presets.test.mjs
```

Restart Claude Code and verify it can invoke `aquakart-motion-studio`.
For an existing marketplace installation, update the `aqua-design` marketplace
and the `aqua-design-skills@aqua-design` plugin to v1.1.1, instead of installing
the same skill directory twice. Restart and verify the listed skills. A clean
checkout can restore all 46 with `bash scripts/install.sh`. For ephemeral Claude
Code environments, continue using `scripts/cloud-setup.sh` from the updated hub.
If the hub is unreachable, the existing third-party fallback cannot restore
the locally authored skills. Do not silently report them installed in that case.

## Optional official Remotion skills

The upstream skills repository does not declare a redistribution license, so
we do not vendor its files. Use the official upstream install route if the
project is eligible to use Remotion and has Node/npm and network access:

```bash
npx skills add remotion-dev/skills --skill remotion-best-practices --skill remotion-create --skill remotion-markup --skill remotion-elements --skill remotion-captions --skill remotion-render --skill remotion-studio --agent claude-code --global --copy
```

Review the installer selection and approve only those skills. This is a separate
installation, not part of the hub's 46. If Remotion is already in the project,
its official docs also describe `npx remotion skills add`. Do not install an
unapproved runtime, use a paid render/API provider, or claim runtime eligibility
just because the skills can be installed. Official sources:
https://github.com/remotion-dev/skills
https://www.remotion.dev/docs/agents/skills
https://www.remotion.dev/docs/license/faq

## First smoke test (not a publishing task)

Invoke `aquakart-motion-studio` with an approved original brand asset and an
existing draft reel. Inspect the current renderer, preserve validated technical
content and create a revised 1080×1920 30 fps draft. Select relevant effects
from the installed module, then implement and visually test the actual renderer
adapter. Use authorized narration or approved local TTS, and time captions to
the spoken audio. Request missing assets, report costs/render time, and return
the draft MP4 plus QA report. Do not schedule or publish.

## Aquakart voices and pronunciation

`voice-sync/narration/` holds the approved AI Awaaz voices (`voices.json`) and the
Telugu pronunciation dictionary (`pronunciation.json`). `narrate.py` turns script
text into narration text; captions always keep the original spelling. Entries with
`"status": "pending"` still need the owner's approval. After a change, run
`python3 voice-sync/narration/test_narrate.py`, then `scripts/build-plugins.sh`.
Existing installs keep their old copy unless reinstalled with
`scripts/install.sh --only voice-sync,video-qa,aquakart-motion-studio --force`.

## Test scope

The effect module exposes 50 dependency-free deterministic frame evaluators.
The catalogue includes 20 scene-format recipes with references to those
evaluators. The tests verify counts, reference integrity, finite and bounded
values, endpoints, and deterministic repeated calls; they do not validate
rendered pixels, narration quality or a finished MP4. Use an approved renderer
and complete the end-to-end smoke test before automating video production.
