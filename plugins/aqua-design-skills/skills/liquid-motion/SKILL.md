---
name: liquid-motion
description: Animate simplified water flow, droplets, ripples, liquid masks, streams and particle motion in educational water treatment reels.
---
# Liquid motion
- Represent physical flow along defined paths with start/end points, visible direction and consistent speed. Use deterministic particle seeds and bounded counts.
- Use a coherent water palette, controlled opacity, specular accents and a readable contrast against surroundings.
- For droplets, use restrained squash on contact and expanding, fading rings. For water wipes, use a clipped layer or circle reveal; ensure reveal reaches corners.
- Show hard-water particles only where factual, and use explicit labels/legend. Keep the animated fluid separate from the actual product image.
- Do not imply that clear-looking or softened water is automatically safe to drink. Avoid unverified contaminant-removal claims.
- CPU first: use CSS/SVG/canvas paths and simple transforms; no real-time fluid simulation required. Use effects samples for ripple, droplet and path progression; adapt them to actual geometry.
