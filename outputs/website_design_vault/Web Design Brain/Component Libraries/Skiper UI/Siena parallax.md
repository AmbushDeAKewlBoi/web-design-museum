---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/media
source: "https://skiper-ui.com/v1/skiper29"
access: "paid"
retrieved: 2026-07-16
---
# Siena parallax

Cinematic parallax documentary inspired from siena.film showcasing scroll-based image scaling and custom SVG mask effects. Features smooth scroll animations, and a video-like presentation with play button overlay.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper29`
- Preview: [open component page](https://skiper-ui.com/v1/skiper29)
- Access at capture: **paid**
- Collection: **Out of the box**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Scroll to see parallax image effects · observe the top image · Watch image scaling animations · Custom SVG mask transformations
- Registry command: `npx shadcn add @skiper-ui/skiper29` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| none | This component is self-contained and doesn't accept any props |

## Production analysis

### Interaction and implementation anatomy

Build on native audio/video controls or provide equivalent play, pause, seek, volume, captions, and state feedback. Keep media state independent from decorative player transitions.

### Accessibility and input

Support keyboard controls, visible focus, captions/transcripts where needed, descriptive control names, and no unexpected autoplay with sound.

### Performance and responsive behavior

Use responsive sources, poster images, preload intentionally, reserve aspect ratio, and avoid decoding large media before user intent.

### Good fit

Appropriate for product demos, music experiences, and editorial media where custom presentation supports the content.

### Avoid or simplify when

Avoid replacing reliable native behavior without reproducing accessibility, buffering, error, and mobile fullscreen states.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
