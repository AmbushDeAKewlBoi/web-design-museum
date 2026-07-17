---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/cursor
source: "https://skiper-ui.com/v1/skiper90"
access: "paid"
retrieved: 2026-07-16
---
# Gradient hover cards

Beautiful gradient cards with mouse-following gradient effects that create a dynamic, colorful overlay on hover, perfect for showcasing content with visual appeal View live demo, source code, and implementation details for this paid React component.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper90`
- Preview: [open component page](https://skiper-ui.com/v1/skiper90)
- Access at capture: **paid**
- Collection: **Crazy Hover**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Hover the card to see the gradient · Move mouse to follow gradient · Works with both theme
- Registry command: `npx shadcn add @skiper-ui/skiper90` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| circleSize | Size of the gradient circle |
| className | Additional CSS classes |
| children | Card content components |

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
