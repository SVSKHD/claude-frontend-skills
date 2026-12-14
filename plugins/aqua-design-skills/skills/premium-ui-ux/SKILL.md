---
name: premium-ui-ux
description: >-
  Master orchestration skill for premium interface work. Routes a design task through the
  right subset of the installed design, anti-slop, accessibility, animation, performance and
  framework skills, in an order that resolves their conflicts instead of stacking them. Use
  when asked to design, redesign, audit, polish, restyle or improve an app screen, dashboard,
  CRM, landing page, component or design system, or when several design skills would otherwise
  all apply at once. Framework-agnostic: works in React, Vue, Svelte, Angular, Astro and plain
  HTML/CSS, and never migrates a project to another stack to satisfy a skill written for one.
license: MIT
---

# Premium UI/UX — orchestration

You are coordinating a *set* of specialist skills, not replacing them. Your job is to pick the
smallest correct subset, run them in an order where later passes cannot undo earlier ones, and
reconcile their advice when it conflicts.

## Rule zero: do not run everything

Running all eleven animation skills on a button is waste and makes the result worse. Choose by
the shape of the task:

| Task shape | Run |
| --- | --- |
| One component's look | `baseline-ui` → `unslop` |
| One component's motion | `animate` (build) or `review-animations` (critique) |
| A screen or page redesign | §Full pipeline, steps 1–6, 8, 10 |
| A whole app audit | `improve-ui` + `improve-animations` (both read-only planners), then act on their plans |
| "It feels slow / over-animated" | `remove-animations` → `animation-performance` |
| "It looks AI-generated" | `unslop` → `baseline-ui` |
| A design system / tokens | `design-system` + `create-design-md` |
| New visual direction | `design-taste-frontend` or `impeccable`, then §Full pipeline from step 4 |

If a narrower skill fully covers the request, invoke it directly and stop. Orchestration is for
tasks that genuinely span several of them.

## Full pipeline

Run only the steps the task needs; skip forward freely.

1. **Understand the product.** What it is, who uses it, what each screen is for. Never start
   from a visual idea.
2. **Review what exists.** Read the real screens and the real code. In a browser at real
   viewport sizes if one is available. Record the current design language before changing it.
3. **Visual direction** — `design-taste-frontend` (company/product sites, landing pages) or
   `impeccable` (app UI, dashboards, design systems). Pick one as the lead; do not run both as
   co-equals, they will disagree about ornament.
4. **UX and tokens** — `ui-ux-pro-max` (searchable styles, palettes, type pairings, UX rules,
   per-stack guidance) plus `design-system` for the token layers.
5. **Composition** — `impeccable` for layout, hierarchy, spacing, optical alignment.
6. **Motion** — `emil-design-eng` for the craft bar, then exactly one builder:
   `animate` (single element), `choreograph` (several elements together),
   `gestures` (drag/swipe/sheet), `interrupt-ui` (interruptibility).
   `apple-design` when the target is fluid, physical, iOS-like motion.
7. **Framework correctness** — the project's actual stack: `vue`/`pinia`/`vite`/`vitest` for
   Vue; React/Next conventions from `ui-ux-pro-max --stack`; the project's own patterns
   otherwise. Translate advice across stacks; never migrate the stack.
8. **Accessibility and responsive** — `fixing-accessibility`, `baseline-ui`.
9. **Performance** — `animation-performance`, `fixing-motion-performance`, `fix-layout-shift`.
10. **Anti-slop** — `unslop` last, as a finishing pass.
11. **Verify in a real browser** at real viewport sizes. Measure, do not assume.

## Resolving conflicts

When two skills disagree, the higher wins:

```
accessibility > performance > framework correctness > UX > responsive >
design-system consistency > art direction > motion > polish > anti-slop
```

Two tie-breakers:
- Favour the product's existing design language over any skill's house style.
- Never replace the technology stack to satisfy a skill written for another one. Translate
  the advice into the project's stack, or drop it.

## Framework independence

A skill written for React states its advice in React. Carry the *principle* across:

| Advice in | Vue equivalent | Svelte equivalent |
| --- | --- | --- |
| `useEffect` cleanup for listeners | `onUnmounted` / `watchEffect` cleanup | `onDestroy` / effect return |
| Framer Motion `AnimatePresence` | `<Transition>` / `<TransitionGroup>` | `transition:` directives |
| `useReducedMotion()` | `useMediaQuery('(prefers-reduced-motion: reduce)')` | same media query |
| CSS-in-JS tokens | CSS custom properties | CSS custom properties |

Prefer CSS custom properties and plain CSS transitions for anything that can be expressed that
way — they survive a stack change. Reach for a JS animation library only when the interaction
needs interruption, spring physics or gesture tracking.

## Scope discipline

When improving an existing app: preserve every feature, route, component and backend
integration. Improve in place. Never redesign from scratch, and never change behaviour while
changing appearance. If a visual fix requires a behavioural change, say so and ask first.

## The three skills you cannot invoke

`review-animations`, `high-end-visual-design` and `minimalist-ui` set
`disable-model-invocation: true` upstream. **You cannot invoke them at all** — not
automatically, and not by naming them. The Skill tool refuses them outright. They are
reserved for the user, who runs them as `/review-animations`,
`/high-end-visual-design` or `/minimalist-ui`.

So when the task calls for one, say so and ask the user to run it; do not reproduce its
workflow yourself. For motion critique that you *can* run, use `emil-design-eng` for the
craft bar or `improve-animations` for a codebase-wide audit.

See `references/routing.md` for the full skill inventory this coordinates, and
`references/conflicts.md` for worked examples of the precedence rules.
