---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/carousel
source: "https://www.vengenceui.com/components/diagonal-carousel"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Diagonal Carousel

Spring-driven diagonal image carousel

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/diagonal-carousel)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/diagonal-carousel`
- Documented dependencies: `npm install framer-motion lucide-react clsx tailwind-merge`
- External imports in source: `framer-motion`, `lucide-react`, `react`
- Detected implementation primitives: Framer Motion

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `items` | `DiagonalCarouselItem[]` | `-` | Slides with src, title, and optional alt values. |
| `activeIndex` | `number` | `-` | Controlled active slide index. |
| `defaultActiveIndex` | `number` | `0` | Initial slide index for uncontrolled usage. |
| `onActiveIndexChange` | `(index: number) => void` | `-` | Called whenever a slide is selected. |
| `loop` | `boolean` | `false` | Wraps previous and next navigation at the ends. |
| `slideSize` | `number` | `260` | Width and height of each image card in pixels. |
| `rotationStep` | `number` | `30` | Rotation difference in degrees between adjacent slides. |
| `verticalStep` | `number` | `120` | Vertical offset in pixels between adjacent slides. |
| `inactiveScale` | `number` | `0.6` | Scale applied to inactive slides. |
| `transition` | `Transition` | `spring` | Framer Motion transition used for carousel movement. |
| `showControls` | `boolean` | `true` | Shows the bottom navigation control bar. |
| `showDots` | `boolean` | `true` | Shows slide position dots inside the controls. |
| `className` | `string` | `-` | Additional classes for the carousel root. |
| `viewportClassName` | `string` | `-` | Additional classes for the clipped viewport. |
| `slideClassName` | `string` | `-` | Additional classes for each animated slide. |
| `imageClassName` | `string` | `-` | Additional classes for each image. |
| `labelClassName` | `string` | `-` | Additional classes for the active slide title. |
| `controlsClassName` | `string` | `-` | Additional classes for the navigation controls. |

## Production analysis

### Interaction and implementation anatomy

Separate the slide model, viewport, navigation controls, pagination, and transition layer. Keep the current index as the source of truth and define wrap, drag, keyboard, and autoplay behavior independently.

### Accessibility and input

Provide previous/next controls, keyboard operation, meaningful slide labels, and a pause control for autoplay. Stop auto-rotation on focus and hover; do not expose off-screen slide content as if it were visible.

### Performance and responsive behavior

Reserve media dimensions, preload only neighboring slides, and lazy-load the rest. Use transform for movement and cap concurrent animated layers on mobile.

### Good fit

Useful for optional visual exploration, portfolios, product imagery, and compact media galleries.

### Avoid or simplify when

Avoid hiding essential copy or primary navigation inside rotating content. A static grid is often more discoverable.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
