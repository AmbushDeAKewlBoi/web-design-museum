---
tags:
  - web-design/ui-ux-pro-max
  - web-design/catalog
source: "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill"
retrieved: 2026-07-16
---
# Application Interface Guidelines

30 records from `app-interface.csv`. [[Web Design Brain/UI UX Pro Max/UI UX Pro Max Knowledge Index|Back to index]].

| Category | Issue | Platform | Description | Do | Don't | Severity |
|---|---|---|---|---|---|---|
| Accessibility | Icon Button Labels | iOS/Android/React Native | Icon-only buttons must expose an accessible label | Set accessibilityLabel or label prop on icon buttons | Icon buttons without accessible names | Critical |
| Accessibility | Form Control Labels | iOS/Android/React Native | All inputs must have a visible label and an accessibility label | Pair Text label with input and set accessibilityLabel | Inputs with placeholder only | Critical |
| Accessibility | Role & Traits | iOS/Android/React Native | Interactive elements must expose correct roles/traits | Use accessibilityRole/button/link/checkbox etc. | Rely on generic views with no roles | High |
| Accessibility | Dynamic Updates | iOS/Android/React Native | Async status updates should be announced to screen readers | Use accessibilityLiveRegion or announceForAccessibility | Update text silently with no announcement | Medium |
| Accessibility | Decorative Icons | iOS/Android/React Native | Decorative icons should be hidden from screen readers | Mark decorative icons as not accessible | Have screen reader read every icon | Medium |
| Touch | Touch Target Size | iOS/Android/React Native | Primary touch targets must be at least 44x44pt | Increase hitSlop or padding to meet minimum | Small icons with tiny touch area | Critical |
| Touch | Touch Spacing | iOS/Android/React Native | Adjacent touch targets need enough spacing | Keep at least 8dp spacing between touchables | Cluster many buttons with no gap | Medium |
| Touch | Gesture Conflicts | iOS/Android/React Native | Custom gestures must not break system scroll/back | Reserve horizontal swipes for carousels | Full-screen custom swipe conflicting with back | High |
| Navigation | Back Behavior | iOS/Android/React Native | Back navigation should be predictable and preserve state | Use navigation.goBack and keep screen state | Reset stack or exit app unexpectedly | Critical |
| Navigation | Bottom Tabs | iOS/Android/React Native | Bottom tab bar should have at most 5 primary items | Use 3–5 tabs and move extras to More/Settings | Overloaded tab bar with many icons | Medium |
| Navigation | Modal Escape | iOS/Android/React Native | Modals/sheets must have clear close actions | Provide close button and swipe-down where platform expects | Trapping users in modal with no obvious exit | High |
| State | Preserve Screen State | iOS/Android/React Native | Returning to a screen should restore its scroll and form state | Keep components mounted or persist state | Reset list scroll and form inputs on every visit | Medium |
| Feedback | Loading Indicators | iOS/Android/React Native | Show visible feedback during network operations | Use ActivityIndicator or skeleton for >300ms operations | Leave button and screen frozen | High |
| Feedback | Success Feedback | iOS/Android/React Native | Confirm successful actions with brief feedback | Show toast/checkmark or banner | Complete actions silently with no confirmation | Medium |
| Feedback | Error Feedback | iOS/Android/React Native | Show clear error messages near the problem | input-level error + summary banner | Only change border color with no explanation | High |
| Forms | Inline Validation | iOS/Android/React Native | Validate inputs on blur or submit with clear messaging | Validate onBlur and onSubmit | Validate on every keystroke causing jank | Medium |
| Forms | Keyboard Type | iOS/Android/React Native | Use appropriate keyboardType and returnKeyType | Match email/tel/number/search types | Use default keyboard for all inputs | Medium |
| Forms | Auto Focus & Next | iOS/Android/React Native | Guide users through form fields with Next/Done flows | Use onSubmitEditing to focus next input | Force users to tap each field manually | Low |
| Forms | Password Visibility | iOS/Android/React Native | Allow toggling password visibility securely | Provide Show/Hide icon toggling secureTextEntry | Force users to type blind with no option | Medium |
| Performance | Virtualize Long Lists | iOS/Android/React Native | Use FlatList/SectionList for lists over ~50 items | Use keyExtractor and initialNumToRender appropriately | Render hundreds of items with ScrollView | High |
| Performance | Image Size & Cache | iOS/Android/React Native | Use correctly sized and cached images | Use Image component with proper resizeMode and caching | Load full-resolution images everywhere | Medium |
| Performance | Debounce High-Freq Events | iOS/Android/React Native | Debounce scroll/search callbacks to avoid jank | Wrap handlers with debounce/throttle | Run heavy logic on every event | Medium |
| Animation | Duration & Easing | iOS/Android/React Native | Micro-interactions should be 150–300ms with native-like easing | Use ease-out for enter/ease-in for exit | Use long or linear animations for core UI | Medium |
| Animation | Respect Reduced Motion | iOS/Android/React Native | Respect OS reduced-motion accessibility setting | Check reduceMotionEnabled and simplify animations | Ignore user motion preferences | Critical |
| Animation | Limited Continuous Motion | iOS/Android/React Native | Reserve infinite animations for loaders and live data | Use looping only where necessary | Keep decorative elements looping forever | Medium |
| Typography | Base Font Size | iOS/Android/React Native | Body text must be readable and support Dynamic Type | Use platform fontScale and at least 14–16pt base | Render critical text below 12pt | High |
| Typography | Dynamic Type Support | iOS/Android/React Native | Support system text scaling without breaking layout | Set allowFontScaling and test large text | Disable scaling on all text globally | High |
| Safe Areas | Safe Area Insets | iOS/Android/React Native | Content must not overlap notches/gesture bars | Wrap screens in SafeAreaView or apply insets | Place tappable content under system bars | High |
| Theming | Light/Dark Contrast | iOS/Android/React Native | Ensure sufficient contrast in both light and dark themes | Use semantic tokens and test both themes | Reuse light-theme grays directly in dark mode | High |
| Anti-Pattern | No Gesture-Only Actions | iOS/Android/React Native | Don't rely solely on hidden gestures for core actions | Provide visible buttons in addition to gestures | Rely on swipe/shake only with no UI affordance | Critical |
