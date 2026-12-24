// Samples the hub's deterministic effect evaluators into numeric lookup tables
// for the Python/cairo adapter. Source: ~/.claude/skills/aquakart-motion-studio
import { sampleEffect, effectIds } from '../../aquakart-motion-studio/scripts/effect-presets.mjs';
import { writeFileSync } from 'node:fs';
const N = 200, out = {};
const num = (s, re) => { const m = s && s.match(re); return m ? m.slice(1).map(Number) : null; };
for (const id of effectIds) {
  out[id] = [];
  for (let i = 0; i <= N; i++) {
    const { style, data } = sampleEffect(id, i / N, {});
    const r = { ...data };
    if (style.opacity !== undefined) r.opacity = style.opacity;
    const t = style.transform || '';
    const tr = num(t, /translate\((-?[\d.]+)px,\s*(-?[\d.]+)px\)/); if (tr) [r.tx, r.ty] = tr;
    const sc2 = num(t, /scale\((-?[\d.]+),\s*(-?[\d.]+)\)/); const sc = num(t, /scale\((-?[\d.]+)\)/);
    if (sc2) [r.sx, r.sy] = sc2; else if (sc) r.sx = r.sy = sc[0];
    const sx = num(t, /scaleX\((-?[\d.]+)\)/); if (sx) r.scaleX = sx[0];
    const sy = num(t, /scaleY\((-?[\d.]+)\)/); if (sy) r.scaleY = sy[0];
    const rot = num(t, /rotate\((-?[\d.]+)deg\)/); if (rot) r.rot = rot[0];
    const bl = num(style.filter, /blur\((-?[\d.]+)px\)/); if (bl) r.blur = bl[0];
    const ins = num(style.clipPath, /inset\((-?[\d.]+)% (-?[\d.]+)% (-?[\d.]+)% (-?[\d.]+)%\)/); if (ins) r.inset = ins;
    const cir = num(style.clipPath, /circle\((-?[\d.]+)% at (-?[\d.]+)% (-?[\d.]+)%\)/); if (cir) r.circle = cir;
    const ls = num(style.letterSpacing, /(-?[\d.]+)px/); if (ls) r.letterSpacing = ls[0];
    out[id].push(r);
  }
}
writeFileSync(process.argv[2], JSON.stringify({ N, effects: out }));
console.log('exported', effectIds.length, 'effects x', N + 1, 'samples');
