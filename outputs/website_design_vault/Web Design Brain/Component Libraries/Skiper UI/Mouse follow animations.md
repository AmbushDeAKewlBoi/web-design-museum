---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/cursor
source: "https://skiper-ui.com/v1/skiper61"
access: "free"
retrieved: 2026-07-16
---
# Mouse follow animations

Interactive mouse follow animations with simple and spring-based tracking effects. Features multiple cursor followers with different animation styles and spring physics.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper61`
- Preview: [open component page](https://skiper-ui.com/v1/skiper61)
- Access at capture: **free**
- Collection: **Minimal interactions**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Try moving the mouse in container · Watch spring-based tracking · Scroll to see different examples
- Registry command: `npx shadcn add @skiper-ui/skiper61` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| None | This component is self-contained and doesn't accept any props |

## Production analysis

### Interaction and implementation anatomy

Treat the pointer effect as progressive enhancement. Maintain a non-pointer base experience, interpolate toward pointer coordinates, and define boundaries and cleanup.

### Accessibility and input

Do not require pointer precision or hover to access content. Disable or simplify on coarse pointers and under reduced-motion preferences.

### Performance and responsive behavior

Use requestAnimationFrame or motion values, avoid React state on every pointer event, cap spawned trail elements, and stop work when off-screen or hidden.

### Good fit

Suitable for expressive portfolios and campaign moments with generous performance budgets.

### Avoid or simplify when

Avoid in productivity apps, touch-first flows, dense interfaces, and pages already using several motion systems.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
