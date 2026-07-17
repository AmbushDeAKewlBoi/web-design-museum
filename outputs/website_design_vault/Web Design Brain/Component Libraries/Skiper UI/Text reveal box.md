---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/text
source: "https://skiper-ui.com/v1/skiper70"
access: "paid"
retrieved: 2026-07-16
---
# Text reveal box

A scroll-triggered text reveal component with smooth word-by-word animations. Features background highlights and text transitions that create an engaging reading experience.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper70`
- Preview: [open component page](https://skiper-ui.com/v1/skiper70)
- Access at capture: **paid**
- Collection: **Minimal interactions**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Scroll to reveal text word by word · Watch smooth text transitions
- Registry command: `npx shadcn add @skiper-ui/skiper70` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| children | Text content to reveal |
| highlight | Word to highlight with special styling |
| highlightTextClass | Custom text classes for highlighted word |
| highlightBgClass | Custom background classes for highlighted word |
| className | Additional CSS classes for the container |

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
