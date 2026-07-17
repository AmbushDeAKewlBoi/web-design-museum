---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/text
source: "https://www.vengenceui.com/components/morph-text"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Morph Text

Blur-morph word rotation effect

- Category: **Text & Motion**
- Documentation: [live page](https://www.vengenceui.com/components/morph-text)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/morph-text`
- Documented dependencies: `npm install clsx tailwind-merge`
- External imports in source: `react`
- Detected implementation primitives: SVG

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `interval` | `number` | `3000` | Duration in ms each word is shown before transitioning. |
| `subtext` | `string` | `-` | Optional subtext rendered beneath the morphing word. |
| `className` | `string` | `-` | Extra classes on the root wrapper. |
| `textClassName` | `string` | `-` | Extra classes on the morphing text container. |
| `subtextClassName` | `string` | `-` | Extra classes on the subtext element. |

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
