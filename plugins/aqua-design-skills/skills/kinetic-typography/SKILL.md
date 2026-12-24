---
name: kinetic-typography
description: Create readable, timed Telugu and English animated typography, text reveals, stagger, keyword emphasis and karaoke captions for video.
---
# Kinetic typography
Use native shaping with a Telugu-capable font such as Noto Sans Telugu, only with verified font rights. Test the actual render: no broken vowel signs, combining marks or split grapheme clusters. Animate Telugu words or grapheme-aware units, not individual Unicode code points.
- Use 1–2 lines per caption; concise alternate-language translation. Avoid simultaneously duplicating the entire headline in caption boxes.
- Select a strong headline, one highlighted word per beat, and a supporting line only if needed.
- Use masked line rise, subtle spring scale, staggered word reveal, color change, tracking or underline; keep the final resting position readable.
- Word emphasis must follow actual narration timestamps. Build captions from the authoritative timed transcript, not guessed evenly spaced text.
- Keep important text inside platform-safe areas. Measure rendered bounding boxes, avoid bottom controls and right-side overlays. Never shrink text until illegible.
- At 1080×1920 prefer headline around 70–110 px and captions around 42–58 px as starting values; adjust after mobile preview.
- Include still-frame checks on the longest Telugu strings and word boundaries. Avoid blinking, strobes and noisy effects.
