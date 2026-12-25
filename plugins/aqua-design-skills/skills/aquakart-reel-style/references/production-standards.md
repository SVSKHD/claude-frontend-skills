# Aquakart reel production standards (owner-approved, mandatory for every reel)

These override older numbers anywhere else in the Aquakart skills. `template/gates.py` enforces the measurable ones.
Reels stay drafts: never publish, upload or schedule without the owner's explicit approval.

## 1. Format
- 1080×1920 native, 30 fps, H.264 High yuv420p (bt709) + AAC 48 kHz, faststart. **28–32 s.** Go longer only if the brief says so.
- Loudness about −16 LUFS, peak ≤ −1 dBFS, music at least 12 dB under the voice.
- Never lower resolution, samples or material quality to save render time. Preview at low samples, deliver at full samples.
- Chat delivery is limited to 30 MiB: keep the high-bitrate master and also make a 2-pass review copy.

## 2. Hook and retention (all must pass)
| Gate | Requirement |
| --- | --- |
| Problem visible | The concrete problem (scale on a tap, a stained glass) is recognisable in frame 1 and the hook is complete by 2 s |
| First movement | Camera and subject both move from frame 1. No fade from black, no logo intro |
| Brightness | Opening two seconds have mean luma ≥ 0.30. Rich is fine, murky is not |
| Hook reading time | At most 7 words on screen. First line readable at frame 1, last line held ≥ 1.2 s |
| First spoken word | By 0.5 s; selected spoken hook complete by 2.0 s for the scheduled workflow |
| Silence | No gap over 1.0 s between spoken words |
| Visual change | A new shot, scale or idea at least every 5 s |
| Static time | No 1 s window in which the picture is effectively still, including the ending |
| Ending | At most 3.2 s after the last word; camera, light or water keeps moving under the text |
| Logo | Original artwork, fixed place, on 100 % of frames including transitions |

- Test at least five distinct spoken hooks. Use `telugu.py hooks` for the ranking and say it is a gloss score, not a prediction.
- The hook contrasts the viewer's world with the problem ("the whole house shines… and your tap?"). It is never a greeting.
- For a festival: problem first, wish last. The wish is the payoff.

## 3. Luxury look
- **Identity:** premium, editorial palettes varied by topic. Emerald, champagne gold and ivory are one approved option; deep teal, navy, warm cream and other deliberate palettes can suit different subjects. Gold is an accent when used, never a gradient fill. Keep Aquakart branding consistent, not every reel's palette identical.
- **Image:** physically based 3D or real photography: real metal, glass and water, soft area lights, shallow focus, one hero per shot. Highlights roll off to warm ivory; they must not clip to yellow or green.
- **Macro:** render close-ups at the size they are shown. Upscaling a plate more than about 1.3× on screen is a defect.
- **Avoid:** subtitle boxes, heavy shadows, bokeh discs, garlands, clip-art, bottom waves, neon glow, stock-looking icons, particles bigger than 3 px.
- **Living detail:** flames flicker and lean, reflections ripple, droplets swell before they fall, tree lights twinkle out of phase, fine dust drifts. Movement is slow and never loops visibly.
- **Check the physics:** flames sit on their wicks and are hidden by objects in front; droplets hang from the lip; reflections move with their source.
- **Check the depth effect:** 2.5D parallax must not bend straight things (glasses, candles, taps). If it does, use a true camera push.
- **Droplets** show the room inverted inside them; a drop with a warm core reads as a light bulb.
- **Limescale** is white and crusty with fine grain, not grey gravel.

## 4. Storytelling and motion direction
1. Hook: problem inside the viewer's beautiful home. 2. Cause: macro. 3. Reflection: water at home. 4. Mechanism: one idea.
5. Result: the same framing as the hook, now clean. 6. Emotion: home and family. 7. Wish or promise. 8. One CTA.
- Return to the hook's framing for the result: before and after should need no words.
- Every camera move has a reason (push = look closer, fall = follow the water, pull back = relief). Ease in and out; no linear moves.
- **Transitions:** at least four different kinds per reel, never the same kind twice in a row, liquid effects at most twice and only where the story is about water. Prefer motivated cuts: match cut on the same object, follow a droplet, focus pull, silk or light wipe.
- One CTA. Festival reels: "Share this with your family". Service reels: the brand's usual ask. End with aquakart.co.in.

## 5. Type and labels
- Telugu primary (Noto Serif Telugu 500–700), English secondary (Cormorant). Captions 54–60 px, current word highlighted.
- Contrast ≥ 4.5:1 for captions against the picture actually behind them; darken the scene softly rather than adding a box.
- Pending words stay ≥ 70 % visible. Light scenes use dark emerald text with a bronze highlight.
- Technical scenes: one plain-language label at a time ("Resin holds the hardness"), held ≥ 1.2 s, plus "Conceptual illustration". Ion symbols only on the ions.
- Safe area: text y 230–1440; keep the right 230 px clear below y 1040. The first two seconds also need this.

## 6. Telugu voice, pronunciation and captions
1. Write captions in normal spelling. Create the voice text with `voice-sync/narration/narrate.py`. Send only that text to the voice.
2. Report every dictionary term that is still pending. Change the dictionary only after the owner has heard and approved the spelling.
3. Reuse an approved take whenever the words have not changed. Re-edit it only inside recorded pauses (keep ≥ 0.14 s before and 0.22 s after), match segment loudness within 1.5 dB, and fade the ends.
4. After re-ordering, the owner must listen for tone and flow. The assistant cannot hear audio and must say so.
5. Word timing comes from an aligner on the final audio, never from even spacing. Caption words and spoken words are one-to-one.
6. Captions appear 0.15–0.25 s before the first word and never overlap the next line.
7. No respelling may appear in captions, subtitle files, titles, descriptions or on-screen text.
8. Check conjuncts and zero-width joiners at full size (క్రిస్మస్‌కి, సాఫ్టెనర్, హార్డ్‌నెస్‌ను); use a shaping engine (raqm/HarfBuzz).

## 7. Before sending
Run `template/gates.py`, look at the contact sheet, then view these at full size: frame 1, the hook, the middle of every transition, each label, the last frame.
Report: gates, voice, characters used, pending pronunciations, licence status, what was not checked, and that nothing was uploaded.

## 8. Scheduled automatic publication
The [required workflow and evidence contract](automated-workflow.md) applies to all owner-authorized scheduled reels. Run `template/prepublish.py` immediately before MCP upload; FAIL, NOT CHECKED, missing skill evidence or unresolved rights/pronunciation blocks that upload. Preserve the final master and its hash; never silently bypass QA.
