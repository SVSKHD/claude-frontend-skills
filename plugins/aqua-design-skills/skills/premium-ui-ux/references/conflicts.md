# Worked conflict cases

The precedence order, highest first:

```
accessibility > performance > framework correctness > UX > responsive >
design-system consistency > art direction > motion > polish > anti-slop
```

## 1. Art direction vs. accessibility

*A visual-direction skill proposes a translucent panel with 60% white text over a photograph.*

Accessibility wins. Measure contrast against the **actual composited background**, not against
the token's nominal colour — a translucent surface has no single background. If the measured
ratio misses 4.5:1 for body text, either raise the surface opacity until it passes, or drop the
translucency on that element. Keep the art direction everywhere it does pass.

## 2. Motion vs. performance

*A motion skill proposes animating `height` on a list that expands.*

Performance wins. `height` triggers layout on every frame. Animate `transform: scaleY()` with a
compensating inner transform, or use `grid-template-rows: 0fr -> 1fr`, or accept a
`max-height` approximation. If none of those reproduce the intended feel, the animation is the
thing that gets cut, not the frame budget.

## 3. Framework correctness vs. a skill's examples

*An animation skill's examples are all Framer Motion; the project is Vue 3 with no animation
library.*

Framework correctness wins, and so does not adding a dependency nobody asked for. Express the
same motion with `<Transition>` and CSS custom properties. Add a library only if the
interaction genuinely needs interruption or spring physics, and say why before adding it.

## 4. Anti-slop vs. the product's existing language

*`unslop` flags the product's established accent gradient as slop.*

Anti-slop is last in precedence, and the tie-breaker favours the existing design language. A
deliberate, consistently applied brand treatment is not slop. Slop is the *unconsidered*
default — the purple-to-indigo gradient nobody chose. Keep the product's own mark; remove the
defaults around it.

## 5. Two design skills disagreeing about ornament

*`design-taste-frontend` wants a hero entrance and a shader scene; `impeccable` wants quiet,
dense, functional composition.*

Neither outranks the other — they are both "art direction". Decide by surface: marketing and
landing pages take the first, application UI and dashboards take the second. Running both as
co-equals on one surface produces a page at war with itself. Pick a lead, and use the other
only for specific techniques that do not fight the lead's thesis.

## 6. Design-system consistency vs. a one-off fix

*A screen needs 14px spacing; the scale has 12 and 16.*

Design-system consistency outranks polish. Use 12 or 16. If 14 is genuinely right and recurs,
that is a proposal to change the scale — made once, deliberately, in the token layer, not an
inline override on one component.
