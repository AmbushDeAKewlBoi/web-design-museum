---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/navigation
source: "https://skiper-ui.com/v1/skiper40"
access: "free"
retrieved: 2026-07-16
---
# CssLink

A collection of beautifully animated link components with lightweight CSS-only hover effects. Features five unique link animations including underline reveals, icon transitions, and blend mode effects. Perfect for creating engaging navigation and call-to-action elements.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper40`
- Preview: [open component page](https://skiper-ui.com/v1/skiper40)
- Access at capture: **free**
- Collection: **Minimal interactions**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Try hover over links to see animations · Lightweight css only animation
- Registry command: `npx shadcn add @skiper-ui/skiper40` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| href | URL or mailto link |
| children | Text content |
| className | Additional classes |

## Production analysis

### Interaction and implementation anatomy

Build on semantic nav, links, and buttons. Separate information architecture from the decorative shell, and make open/closed, active, focus, mobile, and overflow states deterministic.

### Accessibility and input

Support logical tab order, Escape to close overlays, focus return, clear current-page indication, and touch-sized targets. Hover-only discovery is insufficient.

### Performance and responsive behavior

Keep cursor spotlights and blur layers decorative. Prefer CSS state transitions; throttle pointer calculations and disable costly effects on coarse pointers.

### Good fit

Use when the visual treatment clarifies location or elevates a marketing shell without obscuring destinations.

### Avoid or simplify when

Avoid experimental navigation in task-heavy products where speed and predictability matter more than novelty.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
