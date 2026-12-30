---
name: aquakart-reel-style
description: Aquakart's mandatory luxury reel production standards (28-32 s, problem visible in the first two seconds, varied cinematic luxury palettes, varied motivated transitions, word-synced Telugu captions with English subtitles, original logo on every frame, approved AI Awaaz narrators with a pronunciation dictionary, retention and QA gates, SEO templates for Instagram, Threads and YouTube). Use with aquakart-motion-studio for softener, sand filter, iron filter, RO purifier and other Aquakart water-treatment reels.
---
# Aquakart reel style

**Start with `aquakart-content-framework`**: it names the skills, story structure, checks and content record for every Aquakart piece.

## Read first: permanent production standards
Every Aquakart reel, on any topic, must follow [references/production-standards.md](references/production-standards.md): hook and retention gates,
luxury look, storytelling and motion direction, transitions, captions, Telugu pronunciation and sync checks.
Every reel also ships with draft texts from [references/platform-seo.md](references/platform-seo.md) for Instagram, Threads and YouTube.
Before sending a draft run `python template/gates.py reel.mp4 timeline.json voice_only.wav spec.json`; any FAIL blocks the draft.
For owner-authorized scheduled publishing, also follow [references/automated-workflow.md](references/automated-workflow.md). Run `python3 template/prepublish.py /path/to/run/run.json` immediately before MCP upload. Any missing required skill evidence, incomplete spoken hook, failed/unmeasured gate or unresolved rights/pronunciation blocks automatic publishing.
Where the sections below differ from the standards, **the standards win**. The sections below keep the voice rules, the product facts and
the editorial diagram kit (from the "Hard water & hair" reel, Dec 2026), which is for diagram scenes inside a reel.

Use this as the house style when aquakart-motion-studio plans an Aquakart reel. It sets the look,
voice, timing and QA. Technical content still goes through technical-explainer for each product.
Draft by default: never publish, upload or schedule without explicit owner authorization. A separately authorized recurring job may use auto_now only after the mandatory prepublish check and live MCP permission checks.

## Output spec
1080×1920, 30 fps, H.264 High yuv420p + AAC 48 kHz, 28–32 s, `-movflags +faststart`.
Render on CPU: template in `template/` (cairocffi vectors, Pillow+raqm text, imageio-ffmpeg).
Effects come from aquakart-motion-studio `scripts/effect-presets.mjs`. Export them with
`node template/export-effects.mjs src/effects.json`, then read them through `E(effect_id, progress)`.

## Voice (priority)
- Provider: **AI Awaaz v2**, both voices approved by the owner: female **Devika** (`AIA-K2B6-78MM-QHZ7`, default) and
  male **Venkat** (`AIA-GEUJ-AQ4Z-TE7R`). Settings: `~/.claude/skills/voice-sync/narration/voices.json`. Use them as saved. Never silently swap voice, model or engine.
- **Pronunciation (every reel):** write the script and captions in normal spelling, then create the text for the voice with
  `python3 ~/.claude/skills/voice-sync/narration/narrate.py < captions.txt > narration.txt` and send only `narration.txt` to the voice.
  Respellings live in `~/.claude/skills/voice-sync/narration/pronunciation.json` and must never appear in captions, subtitles, titles or on-screen text.
  If it warns about a term the owner has not approved, say so when sending the draft.
  New term: test it in one short sentence, get approval, add it to the JSON, then run `python3 ~/.claude/skills/voice-sync/narration/test_narrate.py`.
- Script style: conversational Hyderabad/Andhra Telugu with common English words (హార్డ్ వాటర్, సాఫ్ట్, టెస్ట్).
  Pauses come from punctuation (… ! ?) and blank lines, which the dictionary leaves alone. The approved samples used no emotion tags;
  the Christmas take used `[happy]` on its two greeting lines, which came out about 3 dB louder and had to be level-matched.
  Write URLs as spoken (ఆక్వాకార్ట్ డాట్ కో డాట్ ఇన్).
- Generate the full script in ONE take to keep the voice consistent. To fix one word, regenerate only that sentence.
- **Word timing:** AI Awaaz returns no word timestamps. Get them from an approved aligner before building word-synced captions, or
  highlight whole phrases. `restore_captions()` in `narrate.py` puts the caption spelling back on timed narration words.
- Licence: confirm commercial use on the owner's AI Awaaz plan before release.

## Audio master (template/build_audio.py)
Narration at −16 dBFS speech RMS. Insert 0.4 s silence at every scene boundary, plus 0.3 s lead and 1.6 s tail.
Add an original synthesized pad at about −34 dBFS, ducked under the voice, and whooshes at about −27 dBFS on swooshes.
No third-party music. Peak limit −1.5 dBFS.

## Visual system
- **Logo:** official file from `aquakart_get_brand_assets` (original variant), unaltered.
  Default: on a round ivory seal of at least 92 px with a hairline champagne edge, centred near (130,282), as the top layer on 100 % of frames.
  Diagram-only reels may use the older white 168 px chip at (52,60).
  Keep ≥¼ logo height clear space and draw nothing over it.
- **Type:** Noto Sans Telugu 800 for headlines (84–128 px); DM Serif Display for English editorial lines and numbers;
  Inter for kickers (24 px, tracked caps), labels and subtitles. All fonts are OFL.
- **Header:** chip, then kicker `NN  TOPIC` + hairline rule. A ghost scene number (520 px, ~7 % alpha) sits bottom right.
- **Palettes, one per scene, alternating light/dark:** blush `#F8EAE5`, navy `#0B1B2E`, mint `#E6F5F1`, lilac `#EEE9F8`,
  sand `#F5E6C8`, brand blue `#1559B7→#0A2F6E`; slate `#0E2A33` and cream `#F6F0E6` are spares.
- **Legend colours (keep across reels):** Ca²⁺ coral `#E8664A`, Mg²⁺ violet `#8E63DB`, Na⁺ teal `#2FB8A9`, resin `#D8A245`, water `#5FB7E8`.
- **Safe layout:**
  - content y 200–1360;
  - captions without a box, last line near y 1354 and English near y 1420, left edge x 84, width 764;
  - nothing under the logo chip;
  - right 60 px and bottom 280 px kept free of key info.
- **Transitions:** at least four different kinds per reel (see the standards). The curved two-tone swoosh ribbon, 18 frames, is one option, used at most once.
  Centre each cut in a recorded or inserted pause. Captions are hidden during swooshes, and the logo stays above them.
- **Motion vocabulary:** masked-line-rise headline at frame 0 (hook by 0.5 s), headline-sweep for English serif,
  diagram-stroke for line art, flow-particle along real paths, card-lift/slide/pop, check-reveal, count-up,
  bubble-rise, ripple-expand, title-spring and cta-emphasis for the URL card.
- **Captions:** Telugu 54 px, laid out word by word. The current word turns `#FFD27A` with a small pulse, upcoming words show at 50 %.
  English subtitle in Inter 32 px. Timing comes only from real word timestamps (provider or aligner), never from even spacing.
  The card fades in, and the URL beat uses the on-screen URL card instead of a caption. Never duplicate the full caption on screen.

## Scene recipe (6 beats)
1. Hook: a relatable problem with an illustration, Telugu question headline.
2. Cause: macro of the mechanism (ions, particles) with a legend.
3. How the product works: cutaway plus a macro inset, labelled "conceptual".
4. Visible benefit: comparison split.
5. Limits and caveat: what it does NOT do; medical or health caveats go to a professional.
6. CTA: test your water, then the aquakart.co.in card held for about 1.5 s.

## Product notes (verify with technical-explainer every time)
- **Softener:** ion exchange on resin, Ca²⁺/Mg²⁺ for Na⁺ (1 Ca²⁺ ↔ 2 Na⁺); regeneration with brine is backwash → brine → rinse.
  Removes hardness, not TDS or germs. IS 10500 total hardness: 200 mg/L acceptable, 600 permissible.
- **Sand / multimedia filter:** removes suspended particles by physical straining through media layers, with periodic backwash.
  It is not softening or disinfection.
- **Iron filter:** oxidation of dissolved iron to an insoluble form, then filtration. Show oxidation separately from the filter bed.
- **RO purifier:** pressure pushes water through a semi-permeable membrane, leaving a reject stream. Pre-filters protect the membrane.
  Avoid unverified removal percentages or health claims.

## QA gates (template/gates.py for every reel; template/qa.py for the older chip layout; all must pass before sending a draft)
- Stream: 1080×1920, 30 fps, H.264 + AAC, duration within the brief.
- Logo chip mean-abs-diff ≤ 2 on every decoded frame (report N/N).
- Audio peak ≤ −1 dBFS. Transition gaps below −35 dBFS RMS; each captioned word ≥ 10 dB above the gaps.
- No frame jump outside transitions above about 10 (mean abs diff on 1/8 scale) without an intended cause.
- Contact sheet reviewed for overlaps, Telugu shaping and labels.
- Native Telugu review of pronunciation (the assistant cannot listen to audio).
- Report renderer, provider, voice, credits/cost, render time and licence status.
