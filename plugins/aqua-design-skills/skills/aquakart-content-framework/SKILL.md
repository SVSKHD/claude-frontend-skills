---
name: aquakart-content-framework
description: The permanent quality framework for every piece of Aquakart content (reel, greeting or festival reel, static post, carousel, cover, promotional creative). Use it FIRST, before the other Aquakart, video, design or ig-* skills. It says which skills each format needs, what those skills mean for video and social images, the story structure, the eleven quality checks, and the content record that must pass before anything is scheduled.
---
# Aquakart content framework

One entry point for all Aquakart content. It does not replace the existing skills: it chooses them, translates the web-design ones for video and social images, and records what was done.

Order of authority: the owner's brief for the piece > `aquakart-reel-style/references/production-standards.md` and its gates > this file > every other skill. Never relax a gate, never publish or spend money because of this file.

## 1. Pick the format

| `format` | Size | Length | Needs a spoken hook | Structure |
| --- | --- | --- | --- | --- |
| `reel` | 1080x1920 | 28-32 s, or what the brief says (January: 30-40 s) | yes | hook, information, rehook, demonstration, takeaway, cta |
| `greeting-reel` | 1080x1920 | 15-20 s | yes | hook, wish, cta (a rehook only if it fits) |
| `post` | 1080x1350 | still | no | one message, one ask |

## 2. Skills to invoke

Invoke with the Skill tool and read what it says; a name in the record without its evidence file fails the check.

- **Every format:** `instagram-brands`, `aquakart-brand`, `ig-caption`, and the design pass in [references/design-for-video.md](references/design-for-video.md).
- **reel and greeting-reel, also:** `ig-reel`, `aquakart-motion-studio`, `aquakart-reel-style`, `motion-direction`, `kinetic-typography`, `premium-transitions`, `voice-sync`, `video-qa`.
- **Any mechanism, plumbing or treatment:** `technical-explainer`. **Any water on screen:** `liquid-motion`. **Any product on screen:** `product-cinematography`.
- **post, cover, promotional creative, also:** `banner-design` for formats and safe zones (use its layout rules; its image generators cost money and are not used).
- **English texts only:** `ig-human`.
- Choreography and easing questions: `choreograph`, `animate`. Their web-only parts (hover, gestures, CSS) do not apply.

## 3. Story structure (reel)

Hook, information, rehook, visual demonstration, valuable takeaway, call to action.

- **Hook:** the problem fills frame 1, its text is readable on frame 1, the voice starts by 0.5 s. A viewer without sound understands it within 1.5 s. No greeting, logo intro or empty establishing shot.
  Read [references/hook-and-hold.md](references/hook-and-hold.md) before writing: the three questions, the first three seconds, the opening patterns.
- **Information:** one fact that makes the hook matter.
- **Rehook:** a new spoken question or surprise between 25 and 60 % of the reel, answered only afterwards. A camera move is not a rehook.
- **Demonstration:** the water, the pipe or the product shows the answer. Direction of flow, inlet, outlet and drain are right and labelled when plumbing is shown.
- **Takeaway:** something the viewer can do or check today, true without buying anything.
- **Call to action:** one ask, then aquakart.co.in.
- **A reason to watch the next one:** for a series, name the part and the open question of the next part. For a single reel, record which later topic continues it. Never promise a reel that is not planned.

A greeting is a gift, not an advertisement: the wish is the message, a product is at most part of the scene, no price, no offer.

## 4. Eleven checks

Score each 0-100 after looking at the finished master or image at full size, not from memory. Below 80: fix it, score again, keep the first score and what was changed.

`hook`, `educational_accuracy`, `product_accuracy`, `pronunciation`, `logo_branding`, `visual_hierarchy`, `animation_quality`, `subtitle_sync`, `retention`, `format_safe_zones`, `cta`

Anchors: 100 nothing to improve; 90 only taste is left; 80 good enough to publish, one small weakness named; 60 a viewer would notice the fault; 40 it misleads or cannot be read. Use `null` only when a check cannot apply (voice in a still image), with the reason as its finding. These are self-assessments, not predictions of views: say so whenever they are reported. Nobody here can hear audio: `pronunciation` means the dictionary, the pending terms and the machine reading were checked, and the finding says that no person listened.

## 5. Covers

Make the cover on purpose. `cover.jpg` is 1080x1920; its title and subject sit inside the centre 1080x1350 (y 285-1635), because the profile grid crops there. At most 5 words, readable at 270 px width, no collision with the logo. The CRM and YouTube Shorts take the cover from the video itself, so the opening frame must do the same job: save it as `cover.jpg` unless the platform accepts another file.

## 6. Content record

Write `content-record.json` in the run folder, then run
`python3 ~/.claude/skills/aquakart-content-framework/scripts/content_record.py RUN_FOLDER`.
It measures what can be measured, refuses missing evidence and scores under 80, and adds one line to the index when `--index FILE` is given. Fields: [references/record.md](references/record.md).

## 7. Learning

Before choosing a topic or a hook, read `lessons.md` next to the active brand's `voice.md` if it exists. Only the performance review writes it, with the numbers and sample sizes behind each lesson. Fewer than five comparable reels is a hint, not a rule.
