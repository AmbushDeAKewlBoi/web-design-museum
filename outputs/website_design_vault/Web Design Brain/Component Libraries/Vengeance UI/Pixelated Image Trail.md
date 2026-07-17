---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/cursor
source: "https://www.vengenceui.com/components/pixelated-image-trail"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Pixelated Image Trail

Cursor trail image reveal

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/pixelated-image-trail)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/pixelated-image-trail`
- Documented dependencies: `npm install clsx tailwind-merge`
- External imports in source: `react`
- Detected implementation primitives: pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `images` | `string[]` | `-` | Array of image URLs for the trail effect. |
| `className` | `string` | `-` | Additional CSS classes. |
| `config` | `Partial<TrailConfig>` | `-` | Override timing and easing values for the reveal, slide, and exit animations. |
| `slices` | `number` | `5` | Number of horizontal mask slices used for the reveal. |
| `spawnThreshold` | `number` | `32` | Pointer distance in pixels before a new trail image appears. Lower values create a denser trail. |
| `smoothing` | `number` | `0.32` | Interpolation factor used to smooth pointer movement. Values closer to 1 follow faster. |
| `imageSize` | `number` | `220` | Rendered trail image size in pixels. |
| `imageLifespan` | `number` | `1500` | Delay in milliseconds before a spawned image begins exiting. |
| `inDuration` | `number` | `280` | Duration in milliseconds for each slice reveal. |
| `outDuration` | `number` | `620` | Duration in milliseconds for fade and scale out. |
| `staggerIn` | `number` | `12` | Delay in milliseconds between slice reveal steps. |
| `staggerOut` | `number` | `9` | Delay in milliseconds between slice hide steps. |
| `slideDuration` | `number` | `1300` | Duration in milliseconds for the image drift after spawning. |
| `slideEasing` | `string` | `cubic-bezier(0.16, 1, 0.3, 1)` | CSS easing for image drift. |
| `easing` | `string` | `cubic-bezier(0.16, 1, 0.3, 1)` | CSS easing for reveal and exit transitions. |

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
