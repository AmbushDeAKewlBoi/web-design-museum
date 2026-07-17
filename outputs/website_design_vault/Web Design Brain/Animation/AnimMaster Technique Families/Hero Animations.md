---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Hero Animations

AnimMaster publicly lists **26** examples in this family. The family covers staged headline, media, CTA, and ambient entrance choreography.

## Reusable implementation model

Sequence content hierarchy first; reserve media dimensions; start only after critical content is readable; keep the CTA interactive.

## Production and accessibility review

The hero is the critical rendering path. Avoid delaying the value proposition, autoplay video without controls, or movement that harms legibility.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
