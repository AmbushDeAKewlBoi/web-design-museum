---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# SVG Animations

AnimMaster publicly lists **11** examples in this family. The family covers stroke drawing, morphing paths, masks, filters, and icon motion.

## Reusable implementation model

Use viewBox-based responsive SVG, stable path data, and CSS/WAAPI/GSAP depending sequencing needs.

## Production and accessibility review

Decorative SVG should be aria-hidden; meaningful graphics need accessible names. Filters can be paint-heavy.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
