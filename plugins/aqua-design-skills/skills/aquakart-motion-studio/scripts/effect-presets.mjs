// Original, dependency-free frame evaluators. Renderer adapters consume style/data.
// progress is scene-local normalized [0,1], not wall time.
const clamp = n => Math.min(1, Math.max(0, n));
const num = (n, fallback) => Number.isFinite(n) ? n : fallback;
const ease = t => 1 - (1-t)**3;
const smooth = t => t*t*(3-2*t);
const blend = (a,b,t) => a+(b-a)*t;
const round = n => Math.round(n*10000)/10000;
const css = (style={},data={}) => ({style,data});
const move = (x=0,y=0,s=1,r=0) => `translate(${round(x)}px,${round(y)}px) scale(${round(s)}) rotate(${round(r)}deg)`;
const clip = (a,b,c,d) => `inset(${round(a)}% ${round(b)}% ${round(c)}% ${round(d)}%)`;
const circle = (p,x=50,y=50) => `circle(${round(p)}% at ${x}% ${y}%)`;
const appear = (t,x,y,s=1,r=0) => css({opacity:round(ease(t)),transform:move(x,y,s,r)});
const overshoot = t => {const x=t-1;return 1+2.2*x*x*x+1.2*x*x};
const phase = (t) => Math.sin(Math.PI*t);
const presets = {
  // Typography
  'word-rise': (t,o)=>appear(t,0,o.distance*(1-ease(t))),
  'word-drop': (t,o)=>appear(t,0,-o.distance*(1-ease(t))),
  'letter-spacing-settle': (t,o)=>css({opacity:round(ease(t)),letterSpacing:`${round(o.distance*.12*(1-ease(t)))}px`}),
  'masked-line-rise': (t,o)=>css({clipPath:clip(100*(1-ease(t)),0,0,0),transform:move(0,o.distance*.4*(1-ease(t)))}),
  'keyword-pulse': t=>css({transform:move(0,0,1+.09*phase(t))},{emphasis:round(phase(t))}),
  'underline-draw': t=>css({transform:`scaleX(${round(ease(t))})`,transformOrigin:'left center'},{pathProgress:round(ease(t))}),
  'type-reveal': t=>css({}, {visibleFraction:round(clamp(t))}), // adapter reveals whole grapheme units
  'karaoke-fill': t=>css({}, {highlightFraction:round(clamp(t))}), // adapter uses measured word timings
  'title-spring': t=>css({opacity:round(ease(t)),transform:move(0,0,.8+.2*overshoot(t))}),
  'headline-sweep': (t,o)=>css({clipPath:clip(0,100*(1-ease(t)),0,0),transform:move(-o.distance*(1-ease(t)),0)}),
  // Transitions
  'wipe-left': t=>css({clipPath:clip(0,100*(1-smooth(t)),0,0)}),
  'wipe-right': t=>css({clipPath:clip(0,0,0,100*(1-smooth(t)))}),
  'wipe-up': t=>css({clipPath:clip(100*(1-smooth(t)),0,0,0)}),
  'wipe-down': t=>css({clipPath:clip(0,0,100*(1-smooth(t)),0)}),
  'iris-open': t=>css({clipPath:circle(150*ease(t))}),
  'iris-close': t=>css({clipPath:circle(150*(1-smooth(t)))}),
  'diagonal-wipe': t=>{const x=round(200*smooth(t));return css({clipPath:`polygon(0 0, ${Math.min(x,100)}% 0, ${Math.max(x-100,0)}% 100%, 0 100%)`});},
  'swoosh-in': (t,o)=>css({opacity:round(ease(t)),transform:move(-o.distance*3*(1-ease(t)),0,1,-4*(1-ease(t))),filter:`blur(${round(14*(1-ease(t)))}px)`}),
  'momentum-out': (t,o)=>css({opacity:round(1-t*t),transform:move(o.distance*3*t*t,0,1,-4*t*t),filter:`blur(${round(12*t*t)}px)`}),
  'focus-reveal': t=>css({opacity:round(ease(t)),filter:`blur(${round(12*(1-ease(t)))}px)`,transform:move(0,0,.96+.04*ease(t))}),
  // Object / camera motion
  'card-pop': t=>css({opacity:round(ease(t)),transform:move(0,0,.65+.35*overshoot(t))}),
  'card-slide': (t,o)=>appear(t,o.distance*(1-ease(t)),0),
  'card-lift': (t,o)=>appear(t,0,o.distance*(1-ease(t)),.94+.06*ease(t)),
  'squash-stretch': t=>{const w=1+.15*Math.sin(2*Math.PI*t)*Math.sin(Math.PI*t);return css({transform:`scale(${round(w)},${round(1/w)})`});},
  'gentle-bounce': (t,o)=>css({transform:move(0,-o.distance*.25*Math.abs(Math.sin(2*Math.PI*t))*(1-t))}),
  'push-in': t=>css({transform:move(0,0,1+.12*smooth(t))}),
  'pull-out': t=>css({transform:move(0,0,1.12-.12*smooth(t))}),
  'pan-left': (t,o)=>css({transform:move(blend(o.distance/2,-o.distance/2,smooth(t)),0)}),
  'pan-right': (t,o)=>css({transform:move(blend(-o.distance/2,o.distance/2,smooth(t)),0)}),
  'parallax-layer': (t,o)=>css({transform:move(o.distance*o.depth*(t-.5),0)}),
  // Liquid
  'droplet-fall': (t,o)=>css({transform:move(0,-o.distance*(1-t*t)),opacity:round(clamp(t*4))}),
  'droplet-impact': t=>{const w=1+.25*phase(t);return css({transform:`scale(${round(w)},${round(1/w)})`});},
  'ripple-expand': t=>css({opacity:round(1-t),transform:move(0,0,.3+1.7*ease(t))},{radiusProgress:round(ease(t))}),
  'water-rise': t=>css({clipPath:clip(100*(1-smooth(t)),0,0,0)},{fillProgress:round(smooth(t))}),
  'water-drain': t=>css({clipPath:clip(100*smooth(t),0,0,0)},{fillProgress:round(1-smooth(t))}),
  'flow-particle': t=>css({}, {particleProgress:round(t)}),
  'stream-trace': t=>css({}, {pathProgress:round(ease(t))}),
  'liquid-mask': t=>css({clipPath:circle(150*smooth(t),50,100)},{fillProgress:round(smooth(t))}),
  'bubble-rise': (t,o)=>css({transform:move(Math.sin(2*Math.PI*t)*o.distance*.1,-t*o.distance),opacity:round(phase(t))}),
  'soft-glow-pulse': t=>css({opacity:round(.35+.65*phase(t)),filter:`blur(${round(4+8*phase(t))}px)`}),
  // Data and diagram motion
  'count-up': t=>css({}, {countProgress:round(ease(t))}),
  'bar-grow': t=>css({transform:`scaleX(${round(ease(t))})`,transformOrigin:'left center'},{countProgress:round(ease(t))}),
  'column-grow': t=>css({transform:`scaleY(${round(ease(t))})`,transformOrigin:'center bottom'},{countProgress:round(ease(t))}),
  'ring-progress': t=>css({}, {pathProgress:round(smooth(t))}),
  'diagram-stroke': t=>css({}, {pathProgress:round(ease(t))}),
  'callout-reveal': (t,o)=>css({opacity:round(ease(t)),transform:move(o.distance*.3*(1-ease(t)),0),clipPath:clip(0,100*(1-ease(t)),0,0)}),
  'comparison-split': t=>css({clipPath:clip(0,100*(1-smooth(t)),0,0)},{dividerProgress:round(smooth(t))}),
  'check-reveal': t=>css({opacity:round(ease(t)),transform:move(0,0,.6+.4*overshoot(t))},{pathProgress:round(ease(t))}),
  'stacked-grid-cell': (t,o)=>appear(t,0,o.distance*.5*(1-ease(t)),.92+.08*ease(t)),
  'cta-emphasis': t=>css({transform:move(0,0,1+.035*phase(t)),opacity:1},{emphasis:round(phase(t))})
};
export const effectIds = Object.freeze(Object.keys(presets));
export function sampleEffect(id, progress, options={}) {
  if (!Object.hasOwn(presets,id)) throw new RangeError(`Unknown effect: ${id}`);
  if (!Number.isFinite(progress)) throw new TypeError('progress must be finite');
  const distance=Math.max(0,Math.min(5000,num(options.distance,80)));
  const depth=Math.max(-4,Math.min(4,num(options.depth,1)));
  return presets[id](clamp(progress),{distance,depth});
}
export function staggerProgress(frame,index,duration,delay=3) {
  if (![frame,index,duration,delay].every(Number.isFinite) || duration<=0 || index<0 || delay<0) throw new RangeError('Invalid stagger arguments');
  return clamp((frame-index*delay)/duration);
}
