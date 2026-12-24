---
name: voice-sync
description: Synchronize Telugu or English narration, visual beats and word-level captions; prepare audio assets without unauthorized paid generation.
---
# Voice sync
- Confirm narration provider, language, budget and voice authorization. For existing recorded narration, reuse it as supplied; no new voice cloning without consent. Never claim an unverified provider was used.
- For Aquakart, use the approved voices and pronunciation dictionary in this skill's [narration](narration/) folder (`voices.json`, `pronunciation.json`). Run `narration/narrate.py` on the script and send only its output to the voice; captions keep the original spelling.
- Keep one audio master. Generate or obtain actual word/sentence timing through an approved local aligner or existing metadata. If only segment times are available, highlight whole phrases rather than invent word timing.
- Verify Telugu pronunciation, English code-mixed terms, punctuation and translation; ask for human review when uncertain.
- Re-using or re-ordering an approved take: cut only inside recorded pauses (keep 0.14 s before and 0.22 s after the words), fade the ends, match segment loudness within 1.5 dB, keep gaps at or under 1 s, and ask the owner to listen for tone and flow. Never claim to have heard it.
- Caption sync: one caption word per spoken word, in order, timed on the final audio; captions lead the first word by 0.15–0.25 s and never overlap the next line. `aquakart-reel-style/template/gates.py` checks order, voice energy under each word and voice spellings leaking on screen.
- Drive scene beats from spoken meaning. Keep a few frames of visual pre-roll for a reveal, then hold on complex diagrams. Avoid overly long empty lead-ins.
- Ensure subtitles match the spoken words and do not overlap. Mix narration clearly, avoid clipping, and use only authorized audio. Do not fetch or reuse protected music; no automatic music addition.
- Export the timed transcript (JSON/SRT) and record provider/cost decisions. Inspect the final audio/video sync before release.
