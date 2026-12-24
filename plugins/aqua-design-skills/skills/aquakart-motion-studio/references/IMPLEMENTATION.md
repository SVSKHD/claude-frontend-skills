# Using the motion recipe library
This is a renderer-independent starting point, not a video engine. JS presets are
pure deterministic frame evaluators: no network, timer, dependency, model or GPU.
The library returns CSS-compatible style properties and explicit scalar data for
an adapter to map onto SVG/canvas/React/other scene elements. For example:

```js
import { sampleEffect, staggerProgress } from './scripts/effect-presets.mjs';
const p = staggerProgress(localFrame, wordIndex, 12, 3);
const {style} = sampleEffect('word-rise',p,{distance:64});
// render the text element with style; keep layout and dimensions in the renderer.
```

For a diagram, map `pathProgress` to the visible fraction of the real path.
For `particleProgress`, evaluate position along the actual path; use staggered
instances and a bounded count. Map `countProgress` to the verified value, and
`visibleFraction` to whole graphemes (Telugu shaping must remain intact).
The `highlightFraction` is supplementary and must never replace actual timed
word boundaries. Map `dividerProgress` to the comparison divider.

For multi-layer transitions, compose incoming and outgoing scenes in the real
renderer, and keep logo/captions outside the transition container as appropriate.
These are starting parameters, not a guarantee of aesthetic quality. Validate
CSS clipping behavior on the chosen renderer and full resolution. Use provided
scene recipes to build original layouts with genuine product imagery and
validated factual content. No external music, fonts, images, or credentials are shipped.

At runtime, inspect available video libraries and their licenses. Remotion
skills are separately installed by the upstream official installer. Eligibility
for Remotion rendering is a different question from installing its skills;
verify commercial eligibility before using the runtime. The standalone preset
module itself has no runtime dependencies. Do not add paid API calls or require
a GPU without user approval.

Run `node --test scripts/effect-presets.test.mjs` inside this skill directory.
This tests evaluator behavior and recipe references, not actual rendered pixels.
A sample full-resolution reel must still be rendered and reviewed in Claude.
