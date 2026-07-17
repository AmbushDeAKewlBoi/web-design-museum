---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Text Animations

AnimMaster publicly lists **14** examples in this family. The family covers splitting, scrambling, kinetic type, masks, counters, and morphing words.

## Reusable implementation model

Keep semantic text stable; mark duplicate visual glyphs hidden; constrain splitting to short copy.

## Production and accessibility review

Avoid repeated screen-reader announcements, layout shifts, unreadable intermediate states, and long per-character DOM lists.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
