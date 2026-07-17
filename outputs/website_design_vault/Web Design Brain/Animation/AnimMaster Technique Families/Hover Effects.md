---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Hover Effects

AnimMaster publicly lists **20** examples in this family. The family covers reveals, masks, tilts, previews, underline, lighting, and media swaps.

## Reusable implementation model

Use hover as enhancement to a complete default state; mirror important feedback for focus and tap.

## Production and accessibility review

Hover does not exist on many touch devices. Never hide required labels or actions behind it.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
