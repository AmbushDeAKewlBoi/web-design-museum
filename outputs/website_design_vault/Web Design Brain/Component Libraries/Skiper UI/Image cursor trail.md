---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/cursor
source: "https://skiper-ui.com/v1/skiper18"
access: "paid"
retrieved: 2026-07-16
---
# Image cursor trail

An interactive mouse trail effect that follows cursor movement with customizable images. Creates a smooth trail of images that appear and disappear as you move your mouse across the screen.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper18`
- Preview: [open component page](https://skiper-ui.com/v1/skiper18)
- Access at capture: **paid**
- Collection: **Crazy Hover**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Move mouse to create image trail
- Registry command: `npx shadcn add @skiper-ui/skiper18` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| items | Array of image paths to use in the trail |
| maxNumberOfImages | Maximum number of images visible in the trail at once |
| distance | Distance threshold for triggering new image (higher = more spread out) |
| imgClass | CSS classes to apply to each image in the trail |
| className | CSS classes to apply to the container |
| fadeAnimation | Enable fade animation for images (auto-removes after 1.5s) |
| children | Additional content to render inside the container |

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
