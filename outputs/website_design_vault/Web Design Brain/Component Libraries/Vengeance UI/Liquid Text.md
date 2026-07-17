---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/text
source: "https://www.vengenceui.com/components/liquid-text"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Liquid Text

Fluid displacement text effect

- Category: **Text & Motion**
- Documentation: [live page](https://www.vengenceui.com/components/liquid-text)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/liquid-text`
- Documented dependencies: `npm install clsx tailwind-merge`
- External imports in source: `react`, `three`
- Detected implementation primitives: canvas, pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `text` | `string` | `'VENGEANCE'` | The text to render with the liquid displacement effect. |
| `className` | `string` | `-` | Additional CSS classes. |
| `fontSize` | `number` | `120` | Font size of the text. |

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
