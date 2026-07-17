---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/scroll
source: "https://skiper-ui.com/v1/skiper30"
access: "free"
retrieved: 2026-07-16
---
# Oliver parallax

A stunning parallax image gallery with smooth scrolling animations. Features multiple columns of images that move at different speeds creating a dynamic depth effect. Perfect for showcasing portfolios or image collections with engaging scroll interactions.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper30`
- Preview: [open component page](https://skiper-ui.com/v1/skiper30)
- Access at capture: **free**
- Collection: **Scroll Effects**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Scroll to see parallax effect · Smooth image column animations
- Registry command: `npx shadcn add @skiper-ui/skiper30` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| none | This component is self-contained and doesn't accept any props |

## Production analysis

### Interaction and implementation anatomy

Separate scroll measurement from visual interpolation. Use IntersectionObserver for discrete enter/leave states and a scroll-progress value for continuous effects; define the static state before wiring motion.

### Accessibility and input

Content must remain available without scrolling choreography. Respect reduced motion, avoid hijacking native scrolling, and provide non-drag controls for any scroll-position handle.

### Performance and responsive behavior

Do not set React state on every scroll event. Use passive listeners, requestAnimationFrame, motion values, or native scroll timelines; animate transform/opacity and stop observers when no longer needed.

### Good fit

Good for progress indicators, staged storytelling, and gentle section reveals when scroll position genuinely adds context.

### Avoid or simplify when

Avoid pinning long reading sections, moving foreground and background at conflicting speeds, or making users scrub precisely to access content.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
