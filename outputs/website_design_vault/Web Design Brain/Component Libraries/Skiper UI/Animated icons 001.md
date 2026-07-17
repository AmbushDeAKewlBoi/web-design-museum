---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/interactive
source: "https://skiper-ui.com/v1/skiper42"
access: "paid"
retrieved: 2026-07-16
---
# Animated icons 001

A collection of beautifully animated interactive icons with hover effects, click animations, and smooth transitions. Each icon demonstrates different animation techniques using Framer Motion, perfect for creating engaging UI elements.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper42`
- Preview: [open component page](https://skiper-ui.com/v1/skiper42)
- Access at capture: **paid**
- Collection: **Minimal interactions**
- Publicly listed dependencies: `framer-motion`, `lucide-react`
- Registry command: `npx shadcn add @skiper-ui/skiper42` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| className | Additional CSS classes for styling |
| color | Color of the spinner bars (for SpinnerIcon) |
| size | Size of the spinner in pixels (for SpinnerIcon) |
| copyText | Text to copy when the icon is clicked (for CopyIcon) |
| Icons | Description |
| SideBarIcon | Expandable sidebar indicator with width animation |
| SourceButton | Code brackets with moving arrows and lines |
| LockSourceButton | 3D rotating lock with perspective effect |
| LogoutIcon | Exit arrow with sliding animation |
| DollerIcon | Dollar sign with 360° rotation |
| CopyIcon | Copy/checkmark toggle with clipboard functionality |
| MusicIcon | Animated waveform bars with play/pause |
| PlusIcon | Plus/minus toggle with rotation |
| HamMenuIcon | Hamburger menu with dynamic bar lengths |
| ChevIcon | Chevron up/down toggle |
| MailIcon | Triangle alert with shake animation |
| WorldIcon | Globe with controllable spin animation |
| FileIcon | Link icon with path drawing animation |
| TrashIcon | Trash can with lid flip animation |
| SendIcon | Send arrow with slide-out effect |
| SpinnerIcon | Loading spinner with fading bars |
| BellIcon | Bell with ring animation and clapper |

## Production analysis

### Interaction and implementation anatomy

Define a plain, usable base state before adding transforms, springs, drag, or reveal behavior. Keep interaction state separate from visual interpolation.

### Accessibility and input

Every drag or gesture needs a click/tap and keyboard alternative. Expose names, roles, states, and instructions without relying on animation alone.

### Performance and responsive behavior

Use motion values or requestAnimationFrame for continuous input, clean up listeners, and reduce complexity on coarse pointers or low-power devices.

### Good fit

Use when manipulation helps users understand content or provides meaningful direct feedback.

### Avoid or simplify when

Avoid interaction that exists only to delay access, hides core controls, or competes with scrolling.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
