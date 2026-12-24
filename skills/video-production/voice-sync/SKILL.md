---
name: voice-sync
description: Synchronize Telugu or English narration, visual beats and word-level captions; prepare audio assets without unauthorized paid generation.
---
# Voice sync
- Confirm narration provider, language, budget and voice authorization. For existing recorded narration, reuse it as supplied; no new voice cloning without consent. Never claim an unverified provider was used.
- For Aquakart, use the approved voices and pronunciation dictionary in this skill's [narration](narration/) folder (`voices.json`, `pronunciation.json`). Run `narration/narrate.py` on the script and send only its output to the voice; captions keep the original spelling.
- Keep one audio master. Generate or obtain actual word/sentence timing through an approved local aligner or existing metadata. If only segment times are available, highlight whole phrases rather than invent word timing.
- Verify Telugu pronunciation, English code-mixed terms, punctuation and translation; ask for human review when uncertain.
- Drive scene beats from spoken meaning. Keep a few frames of visual pre-roll for a reveal, then hold on complex diagrams. Avoid overly long empty lead-ins.
- Ensure subtitles match the spoken words and do not overlap. Mix narration clearly, avoid clipping, and use only authorized audio. Do not fetch or reuse protected music; no automatic music addition.
- Export the timed transcript (JSON/SRT) and record provider/cost decisions. Inspect the final audio/video sync before release.
