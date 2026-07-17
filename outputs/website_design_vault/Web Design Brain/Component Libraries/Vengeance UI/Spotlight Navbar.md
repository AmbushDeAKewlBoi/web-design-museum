---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/navigation
source: "https://www.vengenceui.com/components/spotlight-navbar"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Spotlight Navbar

Navbar with animated spotlight effect

- Category: **Navbar & Docs**
- Documentation: [live page](https://www.vengenceui.com/components/spotlight-navbar)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/spotlight-navbar`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: Framer Motion, pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `items` | `NavItem[]` | `-` | Array of navigation items. |
| `className` | `string` | `-` | Additional CSS classes. |
| `defaultActiveIndex` | `number` | `0` | Initial active item index. |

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
