---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/media
source: "https://skiper-ui.com/v1/skiper67"
access: "free"
retrieved: 2026-07-16
---
# Video player 001

An interactive video player component with a hover effect and modal popup. Features a video thumbnail with a play button overlay that follows the cursor, and opens a full-screen video player modal with custom controls using media-chrome.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper67`
- Preview: [open component page](https://skiper-ui.com/v1/skiper67)
- Access at capture: **free**
- Collection: **Video Players**
- Publicly listed dependencies: `framer-motion`, `media-chrome`
- Public interaction classification: Hover to see the play button follow your cursor · Click to open the video player modal · Watch video player with custom controls
- Registry command: `npx shadcn add @skiper-ui/skiper67` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| Sub components | Description |
| <VideoPlayer /> | Main video player container component |
| <VideoPlayerContent /> | Video element with media-chrome integration |
| <VideoPlayerControlBar /> | Container for video control buttons |
| <VideoPlayerPlayButton /> | Play/pause button control |
| <VideoPlayerTimeRange /> | Video timeline scrubber control |
| <VideoPlayerMuteButton /> | Mute/unmute button control |
| style | Style object for the video player container |
| className | Additional CSS classes |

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
