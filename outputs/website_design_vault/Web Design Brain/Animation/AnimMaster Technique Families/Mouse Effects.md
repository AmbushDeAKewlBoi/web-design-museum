---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Mouse Effects

AnimMaster publicly lists **20** examples in this family. The family covers cursor trails, magnetic attraction, spotlights, distortion, and pointer-following media.

## Reusable implementation model

Keep pointer coordinates outside React render state; interpolate with rAF/motion values; cap spawned elements.

## Production and accessibility review

Disable on coarse pointers and reduced motion. Avoid custom cursors that obscure native affordances.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
