---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/text
source: "https://www.vengenceui.com/components/animated-number"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Animated Number

Smooth numeric transitions

- Category: **Text & Motion**
- Documentation: [live page](https://www.vengenceui.com/components/animated-number)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/animated-number`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: Framer Motion

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `value` | `number` | `0` | The target number to animate to. |
| `duration` | `number` | `1` | Duration of the animation in seconds. |
| `className` | `string` | `-` | Additional CSS classes. |
| `formatter` | `(value: number) => string` | `-` | Custom formatting function for the displayed number. |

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
