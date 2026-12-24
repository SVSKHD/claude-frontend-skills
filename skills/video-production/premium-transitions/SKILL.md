---
name: premium-transitions
description: Implement purposeful smooth video transitions including masked wipes, liquid reveals, squash and stretch, momentum cuts and match transitions with frame-based motion.
---
# Premium transitions
- Compute all motion by frame and scene duration; support deterministic random-access rendering. Clamp progress; never depend on wall-clock timers or browser transition state.
- Start with 6–16 frames at 30 fps, adjust to subject and narration. Use easing with clean rest states. Most transitions should not delay or obscure information.
- Carry subject position, scale or shape into a match cut. Use diagonal or directional wipes for chapter changes, liquid masks for water, brief motion blur for fast movement, restrained elastic feedback for cards.
- Keep a logo overlay out of transition containers. Avoid black flashes, strobing, unexplained rotation, excessive blur, abrupt lighting jumps or dead frames.
- Use the effect preset module from aquakart-motion-studio. Validate progress at start/mid/end; inspect actual rendered frames for continuity and crop.
- Do not use generic transitions on every scene. Hard cuts are acceptable when they serve story rhythm.
