---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/text
source: "https://skiper-ui.com/v1/skiper27"
access: "paid"
retrieved: 2026-07-16
---
# Rolling text

Rolling text animation with staggered timing and delay effects from center to edges, triggered by scroll

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper27`
- Preview: [open component page](https://skiper-ui.com/v1/skiper27)
- Access at capture: **paid**
- Collection: **Minimal interactions**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Scroll to trigger rolling text animations · Letters roll with staggered timing from center
- Registry command: `npx shadcn add @skiper-ui/skiper27` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| text | The text to animate with rolling effect |
| speed | Delay between letters (0.05 is good) |
| className | Additional CSS classes for styling |
| duration | Total animation duration (4 is good) |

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
