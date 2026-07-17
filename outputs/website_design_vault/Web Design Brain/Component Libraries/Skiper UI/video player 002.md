---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/media
source: "https://skiper-ui.com/v1/skiper91"
access: "paid"
retrieved: 2026-07-16
---
# video player 002

A fully customizable video player with smooth scrubbing and a streachable slider, hover time display, and spring-based animations for play/pause controls and progress tracking

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper91`
- Preview: [open component page](https://skiper-ui.com/v1/skiper91)
- Access at capture: **paid**
- Collection: **Video Players**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Hover over controls to see layout changes · Click to play/pause on video · Drag slider to scrub video · Try stretching the sliders on corners
- Registry command: `npx shadcn add @skiper-ui/skiper91` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| No props required | This component is self-contained and doesn't accept any props |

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
