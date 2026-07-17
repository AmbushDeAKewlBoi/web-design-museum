---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Sliders

AnimMaster publicly lists **23** examples in this family. The family covers drag, wheel, button, pagination, and autoplay slide systems.

## Reusable implementation model

Use a single index model, semantic controls, snap points, and lazy neighboring media.

## Production and accessibility review

Follow WAI carousel guidance: keyboard controls, pause autoplay, stop on focus/hover, announce changes carefully.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
