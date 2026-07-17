---
tags:
  - web-design/ui-ux-pro-max
  - web-design/catalog
source: "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill"
retrieved: 2026-07-16
---
# UX Guidelines

99 records from `ux-guidelines.csv`. [[Web Design Brain/UI UX Pro Max/UI UX Pro Max Knowledge Index|Back to index]].

| Category | Issue | Platform | Description | Do | Don't | Severity |
|---|---|---|---|---|---|---|
| Navigation | Smooth Scroll | Web | Anchor links should scroll smoothly to target section | Use scroll-behavior: smooth on html element | Jump directly without transition | High |
| Navigation | Sticky Navigation | Web | Fixed nav should not obscure content | Add padding-top to body equal to nav height | Let nav overlap first section content | Medium |
| Navigation | Active State | All | Current page/section should be visually indicated | Highlight active nav item with color/underline | No visual feedback on current location | Medium |
| Navigation | Back Button | Mobile | Users expect back to work predictably | Preserve navigation history properly | Break browser/app back button behavior | High |
| Navigation | Deep Linking | All | URLs should reflect current state for sharing | Update URL on state/view changes | Static URLs for dynamic content | Medium |
| Navigation | Breadcrumbs | Web | Show user location in site hierarchy | Use for sites with 3+ levels of depth | Use for flat single-level sites | Low |
| Animation | Excessive Motion | All | Too many animations cause distraction and motion sickness | Animate 1-2 key elements per view maximum | Animate everything that moves | High |
| Animation | Duration Timing | All | Animations should feel responsive not sluggish | Use 150-300ms for micro-interactions | Use animations longer than 500ms for UI | Medium |
| Animation | Reduced Motion | All | Respect user's motion preferences | Check prefers-reduced-motion media query | Ignore accessibility motion settings | High |
| Animation | Loading States | All | Show feedback during async operations | Use skeleton screens or spinners | Leave UI frozen with no feedback | High |
| Animation | Hover vs Tap | All | Hover effects don't work on touch devices | Use click/tap for primary interactions | Rely only on hover for important actions | High |
| Animation | Continuous Animation | All | Infinite animations are distracting | Use for loading indicators only | Use for decorative elements | Medium |
| Animation | Transform Performance | Web | Some CSS properties trigger expensive repaints | Use transform and opacity for animations | Animate width/height/top/left properties | Medium |
| Animation | Easing Functions | All | Linear motion feels robotic | Use ease-out for entering ease-in for exiting | Use linear for UI transitions | Low |
| Layout | Z-Index Management | Web | Stacking context conflicts cause hidden elements | Define z-index scale system (10 20 30 50) | Use arbitrary large z-index values | High |
| Layout | Overflow Hidden | Web | Hidden overflow can clip important content | Test all content fits within containers | Blindly apply overflow-hidden | Medium |
| Layout | Fixed Positioning | Web | Fixed elements can overlap or be inaccessible | Account for safe areas and other fixed elements | Stack multiple fixed elements carelessly | Medium |
| Layout | Stacking Context | Web | New stacking contexts reset z-index | Understand what creates new stacking context | Expect z-index to work across contexts | Medium |
| Layout | Content Jumping | Web | Layout shift when content loads is jarring | Reserve space for async content | Let images/content push layout around | High |
| Layout | Viewport Units | Web | 100vh can be problematic on mobile browsers | Use dvh or account for mobile browser chrome | Use 100vh for full-screen mobile layouts | Medium |
| Layout | Container Width | Web | Content too wide is hard to read | Limit max-width for text content (65-75ch) | Let text span full viewport width | Medium |
| Touch | Touch Target Size | Mobile | Small buttons are hard to tap accurately | Minimum 44x44px touch targets | Tiny clickable areas | High |
| Touch | Touch Spacing | Mobile | Adjacent touch targets need adequate spacing | Minimum 8px gap between touch targets | Tightly packed clickable elements | Medium |
| Touch | Gesture Conflicts | Mobile | Custom gestures can conflict with system | Avoid horizontal swipe on main content | Override system gestures | Medium |
| Touch | Tap Delay | Mobile | 300ms tap delay feels laggy | Use touch-action CSS or fastclick | Default mobile tap handling | Medium |
| Touch | Pull to Refresh | Mobile | Accidental refresh is frustrating | Disable where not needed | Enable by default everywhere | Low |
| Touch | Haptic Feedback | Mobile | Tactile feedback improves interaction feel | Use for confirmations and important actions | Overuse vibration feedback | Low |
| Interaction | Focus States | All | Keyboard users need visible focus indicators | Use visible focus rings on interactive elements | Remove focus outline without replacement | High |
| Interaction | Hover States | Web | Visual feedback on interactive elements | Change cursor and add subtle visual change | No hover feedback on clickable elements | Medium |
| Interaction | Active States | All | Show immediate feedback on press/click | Add pressed/active state visual change | No feedback during interaction | Medium |
| Interaction | Disabled States | All | Clearly indicate non-interactive elements | Reduce opacity and change cursor | Confuse disabled with normal state | Medium |
| Interaction | Loading Buttons | All | Prevent double submission during async actions | Disable button and show loading state | Allow multiple clicks during processing | High |
| Interaction | Error Feedback | All | Users need to know when something fails | Show clear error messages near problem | Silent failures with no feedback | High |
| Interaction | Success Feedback | All | Confirm successful actions to users | Show success message or visual change | No confirmation of completed action | Medium |
| Interaction | Confirmation Dialogs | All | Prevent accidental destructive actions | Confirm before delete/irreversible actions | Delete without confirmation | High |
| Accessibility | Color Contrast | All | Text must be readable against background | Minimum 4.5:1 ratio for normal text | Low contrast text | High |
| Accessibility | Color Only | All | Don't convey information by color alone | Use icons/text in addition to color | Red/green only for error/success | High |
| Accessibility | Alt Text | All | Images need text alternatives | Descriptive alt text for meaningful images | Empty or missing alt attributes | High |
| Accessibility | Heading Hierarchy | Web | Screen readers use headings for navigation | Use sequential heading levels h1-h6 | Skip heading levels or misuse for styling | Medium |
| Accessibility | ARIA Labels | All | Interactive elements need accessible names | Add aria-label for icon-only buttons | Icon buttons without labels | High |
| Accessibility | Keyboard Navigation | Web | All functionality accessible via keyboard | Tab order matches visual order | Keyboard traps or illogical tab order | High |
| Accessibility | Screen Reader | All | Content should make sense when read aloud | Use semantic HTML and ARIA properly | Div soup with no semantics | Medium |
| Accessibility | Form Labels | All | Inputs must have associated labels | Use label with for attribute or wrap input | Placeholder-only inputs | High |
| Accessibility | Error Messages | All | Error messages must be announced | Use aria-live or role=alert for errors | Visual-only error indication | High |
| Accessibility | Skip Links | Web | Allow keyboard users to skip navigation | Provide skip to main content link | No skip link on nav-heavy pages | Medium |
| Performance | Image Optimization | All | Large images slow page load | Use appropriate size and format (WebP) | Unoptimized full-size images | High |
| Performance | Lazy Loading | All | Load content as needed | Lazy load below-fold images and content | Load everything upfront | Medium |
| Performance | Code Splitting | Web | Large bundles slow initial load | Split code by route/feature | Single large bundle | Medium |
| Performance | Caching | Web | Repeat visits should be fast | Set appropriate cache headers | No caching strategy | Medium |
| Performance | Font Loading | Web | Web fonts can block rendering | Use font-display swap or optional | Invisible text during font load | Medium |
| Performance | Third Party Scripts | Web | External scripts can block rendering | Load non-critical scripts async/defer | Synchronous third-party scripts | Medium |
| Performance | Bundle Size | Web | Large JavaScript slows interaction | Monitor and minimize bundle size | Ignore bundle size growth | Medium |
| Performance | Render Blocking | Web | CSS/JS can block first paint | Inline critical CSS defer non-critical | Large blocking CSS files | Medium |
| Forms | Input Labels | All | Every input needs a visible label | Always show label above or beside input | Placeholder as only label | High |
| Forms | Error Placement | All | Errors should appear near the problem | Show error below related input | Single error message at top of form | Medium |
| Forms | Inline Validation | All | Validate as user types or on blur | Validate on blur for most fields | Validate only on submit | Medium |
| Forms | Input Types | All | Use appropriate input types | Use email tel number url etc | Text input for everything | Medium |
| Forms | Autofill Support | Web | Help browsers autofill correctly | Use autocomplete attribute properly | Block or ignore autofill | Medium |
| Forms | Required Indicators | All | Mark required fields clearly | Use asterisk or (required) text | No indication of required fields | Medium |
| Forms | Password Visibility | All | Let users see password while typing | Toggle to show/hide password | No visibility toggle | Medium |
| Forms | Submit Feedback | All | Confirm form submission status | Show loading then success/error state | No feedback after submit | High |
| Forms | Input Affordance | All | Inputs should look interactive | Use distinct input styling | Inputs that look like plain text | Medium |
| Forms | Mobile Keyboards | Mobile | Show appropriate keyboard for input type | Use inputmode attribute | Default keyboard for all inputs | Medium |
| Responsive | Mobile First | Web | Design for mobile then enhance for larger | Start with mobile styles then add breakpoints | Desktop-first causing mobile issues | Medium |
| Responsive | Breakpoint Testing | Web | Test at all common screen sizes | Test at 320 375 414 768 1024 1440 | Only test on your device | Medium |
| Responsive | Touch Friendly | Web | Mobile layouts need touch-sized targets | Increase touch targets on mobile | Same tiny buttons on mobile | High |
| Responsive | Readable Font Size | All | Text must be readable on all devices | Minimum 16px body text on mobile | Tiny text on mobile | High |
| Responsive | Viewport Meta | Web | Set viewport for mobile devices | Use width=device-width initial-scale=1 | Missing or incorrect viewport | High |
| Responsive | Horizontal Scroll | Web | Avoid horizontal scrolling | Ensure content fits viewport width | Content wider than viewport | High |
| Responsive | Image Scaling | Web | Images should scale with container | Use max-width: 100% on images | Fixed width images overflow | Medium |
| Responsive | Table Handling | Web | Tables can overflow on mobile | Use horizontal scroll or card layout | Wide tables breaking layout | Medium |
| Typography | Line Height | All | Adequate line height improves readability | Use 1.5-1.75 for body text | Cramped or excessive line height | Medium |
| Typography | Line Length | Web | Long lines are hard to read | Limit to 65-75 characters per line | Full-width text on large screens | Medium |
| Typography | Font Size Scale | All | Consistent type hierarchy aids scanning | Use consistent modular scale | Random font sizes | Medium |
| Typography | Font Loading | Web | Fonts should load without layout shift | Reserve space with fallback font | Layout shift when fonts load | Medium |
| Typography | Contrast Readability | All | Body text needs good contrast | Use darker text on light backgrounds | Gray text on gray background | High |
| Typography | Heading Clarity | All | Headings should stand out from body | Clear size/weight difference | Headings similar to body text | Medium |
| Feedback | Loading Indicators | All | Show system status during waits | Show spinner/skeleton for operations > 300ms | No feedback during loading | High |
| Feedback | Empty States | All | Guide users when no content exists | Show helpful message and action | Blank empty screens | Medium |
| Feedback | Error Recovery | All | Help users recover from errors | Provide clear next steps | Error without recovery path | Medium |
| Feedback | Progress Indicators | All | Show progress for multi-step processes | Step indicators or progress bar | No indication of progress | Medium |
| Feedback | Toast Notifications | All | Transient messages for non-critical info | Auto-dismiss after 3-5 seconds | Toasts that never disappear | Medium |
| Feedback | Confirmation Messages | All | Confirm successful actions | Brief success message | Silent success | Medium |
| Content | Truncation | All | Handle long content gracefully | Truncate with ellipsis and expand option | Overflow or broken layout | Medium |
| Content | Date Formatting | All | Use locale-appropriate date formats | Use relative or locale-aware dates | Ambiguous date formats | Low |
| Content | Number Formatting | All | Format large numbers for readability | Use thousand separators or abbreviations | Long unformatted numbers | Low |
| Content | Placeholder Content | All | Show realistic placeholders during dev | Use realistic sample data | Lorem ipsum everywhere | Low |
| Onboarding | User Freedom | All | Users should be able to skip tutorials | Provide Skip and Back buttons | Force linear unskippable tour | Medium |
| Search | Autocomplete | Web | Help users find results faster | Show predictions as user types | Require full type and enter | Medium |
| Search | No Results | Web | Dead ends frustrate users | Show 'No results' with suggestions | Blank screen or '0 results' | Medium |
| Data Entry | Bulk Actions | Web | Editing one by one is tedious | Allow multi-select and bulk edit | Single row actions only | Low |
| AI Interaction | Disclaimer | All | Users need to know they talk to AI | Clearly label AI generated content | Present AI as human | High |
| AI Interaction | Streaming | All | Waiting for full text is slow | Stream text response token by token | Show loading spinner for 10s+ | Medium |
| Spatial UI | Gaze Hover | VisionOS | Elements should respond to eye tracking before pinch | Scale/highlight element on look | Static element until pinch | High |
| Spatial UI | Depth Layering | VisionOS | UI needs Z-depth to separate content from environment | Use glass material and z-offset | Flat opaque panels blocking view | Medium |
| Sustainability | Auto-Play Video | Web | Video consumes massive data and energy | Click-to-play or pause when off-screen | Auto-play high-res video loops | Medium |
| Sustainability | Asset Weight | Web | Heavy 3D/Image assets increase carbon footprint | Compress and lazy load 3D models | Load 50MB textures | Medium |
| AI Interaction | Feedback Loop | All | AI needs user feedback to improve | Thumps up/down or 'Regenerate' | Static output only | Low |
| Accessibility | Motion Sensitivity | All | Parallax/Scroll-jacking causes nausea | Respect prefers-reduced-motion | Force scroll effects | High |
