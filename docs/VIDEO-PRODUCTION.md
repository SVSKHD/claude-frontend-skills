# Aquakart Motion Studio: Claude Code installation

The hub has 61 skills, including 12 original, model-invocable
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
and the `aqua-design-skills@aqua-design` plugin to v1.2.0, instead of installing
the same skill directory twice. Restart and verify the listed skills. A clean
checkout can restore all 60 with `bash scripts/install.sh`. For ephemeral Claude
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
installation, not part of the hub's 60. If Remotion is already in the project,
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

## Aquakart production standards

`aquakart-reel-style/references/production-standards.md` is mandatory for every Aquakart reel (hook, retention, luxury look,
motion, captions, Telugu checks). `references/platform-seo.md` has the Instagram, Threads and YouTube templates.
`python aquakart-reel-style/template/gates.py reel.mp4 timeline.json voice_only.wav spec.json` checks a finished file; any FAIL blocks the draft.

## Test scope

The effect module exposes 50 dependency-free deterministic frame evaluators.
The catalogue includes 20 scene-format recipes with references to those
evaluators. The tests verify counts, reference integrity, finite and bounded
values, endpoints, and deterministic repeated calls; they do not validate
rendered pixels, narration quality or a finished MP4. Use an approved renderer
and complete the end-to-end smoke test before automating video production.

## Aquakart content framework

`aquakart-content-framework` is the entry point for every Aquakart reel, greeting, post and cover. It names the skills each format needs, translates the web-design and hook skills for video, and `scripts/content_record.py RUN_FOLDER` refuses a piece without evidence for the skills used or with a check under 80.
Test: `python3 skills/video-production/aquakart-content-framework/scripts/test_content_record.py`
