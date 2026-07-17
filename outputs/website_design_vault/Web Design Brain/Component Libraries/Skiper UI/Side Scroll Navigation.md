---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/navigation
source: "https://skiper-ui.com/v1/skiper60"
access: "paid"
retrieved: 2026-07-16
---
# Side Scroll Navigation

A dynamic terms and conditions page with smooth scroll-based navigation and animated active section indicators. Features a sticky sidebar navigation that highlights the current section as users scroll through the content.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper60`
- Preview: [open component page](https://skiper-ui.com/v1/skiper60)
- Access at capture: **paid**
- Collection: **Scroll Effects**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Try scrolling to navigate through terms sections · Try clicking sidebar links to jump to sections
- Registry command: `npx shadcn add @skiper-ui/skiper60` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| title | The main title displayed at the top of the page |
| terms | Array of term items with id, title, and content |
| className | Additional CSS classes for styling |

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
