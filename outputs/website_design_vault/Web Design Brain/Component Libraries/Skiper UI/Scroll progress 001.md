---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/text
source: "https://skiper-ui.com/v1/skiper89"
access: "free"
retrieved: 2026-07-16
---
# Scroll progress 001

A draggable circular scroll progress indicator that shows scroll percentage with a circular progress bar and animated number counter, positioned at the top of the page View live demo, source code, and implementation details for this free React component.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper89`
- Preview: [open component page](https://skiper-ui.com/v1/skiper89)
- Access at capture: **free**
- Collection: **Scroll Effects**
- Publicly listed dependencies: `framer-motion`, `@number-flow/react`
- Public interaction classification: Scroll to see the progress · Drag the progress indicator
- Registry command: `npx shadcn add @skiper-ui/skiper89` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| No props required | This component is self-contained and doesn't accept any props |

## Production analysis

### Interaction and implementation anatomy

Keep a stable semantic text node or accessible equivalent, then layer animated glyphs or masks for presentation. Define how width changes, wrapping, and localization behave.

### Accessibility and input

Prevent screen readers from announcing intermediate characters repeatedly. Respect reduced motion, preserve selectable/copyable text where appropriate, and never encode meaning only through animation.

### Performance and responsive behavior

Avoid one permanent animation object per character for long passages. Limit splitting to short headlines and clean up timers, observers, and animation instances.

### Good fit

Best for short hero phrases, numeric milestones, or state changes where motion supports attention.

### Avoid or simplify when

Avoid for body copy, rapidly updating assistive announcements, or text whose layout must remain perfectly stable.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
