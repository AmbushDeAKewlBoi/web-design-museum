---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/cursor
source: "https://skiper-ui.com/v1/skiper59"
access: "paid"
retrieved: 2026-07-16
---
# Drawing cursor effect

Interactive drawing cursor effect with canvas-based line drawing. Features a custom cursor that draws lines as you move the mouse, creating a unique drawing experience with customizable stroke properties.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper59`
- Preview: [open component page](https://skiper-ui.com/v1/skiper59)
- Access at capture: **paid**
- Collection: **Crazy Hover**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Try moving your mouse around · Watch the drawing trail appear
- Registry command: `npx shadcn add @skiper-ui/skiper59` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| children | Content to display over canvas |
| type | Drawing mode type |
| strokeColor | Drawing line color |
| strokeWidth | Drawing line width |
| followEffect | Enable fade-out effect |
| customCursor | Show custom cursor |
| className | Additional CSS classes |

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
