---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/cursor
source: "https://www.vengenceui.com/components/image-trail"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Image Trail

Cursor-following image trail effect

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/image-trail)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/image-trail`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: Framer Motion, pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `images` | `Array<string \| ImageTrailImage>` | `DEFAULT_IMAGES` | Images cycled through as the cursor moves. |
| `children` | `React.ReactNode` | `-` | Content rendered beneath the image trail overlay. |
| `className` | `string` | `-` | Additional classes for the tracking wrapper. |
| `threshold` | `number` | `80` | Minimum pointer distance in pixels before another image appears. |
| `minDelay` | `number` | `50` | Minimum delay in milliseconds between spawned trail images. |
| `duration` | `number` | `1000` | Time in milliseconds before a trail image is removed. |
| `maxItems` | `number` | `8` | Maximum number of active trail images kept in the DOM. |
| `rotationRange` | `number` | `40` | Random rotation range in degrees. |
| `imageClassName` | `string` | `-` | Additional classes for each trailing image. |
| `overlayClassName` | `string` | `-` | Additional classes for the absolute overlay layer. |
| `transition` | `Transition` | `spring` | Framer Motion transition used for image enter animation. |
| `exitTransition` | `Transition` | `{ duration: 0.4 }` | Framer Motion transition used when images exit. |
| `disabled` | `boolean` | `false` | Disables spawning new trail images. |

## Production analysis

### Interaction and implementation anatomy

Treat the pointer effect as progressive enhancement. Maintain a non-pointer base experience, interpolate toward pointer coordinates, and define boundaries and cleanup.

### Accessibility and input

Do not require pointer precision or hover to access content. Disable or simplify on coarse pointers and under reduced-motion preferences.

### Performance and responsive behavior

Use requestAnimationFrame or motion values, avoid React state on every pointer event, cap spawned trail elements, and stop work when off-screen or hidden.

### Good fit

Suitable for expressive portfolios and campaign moments with generous performance budgets.

### Avoid or simplify when

Avoid in productivity apps, touch-first flows, dense interfaces, and pages already using several motion systems.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
