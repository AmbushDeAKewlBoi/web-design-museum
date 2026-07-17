---
tags:
  - web-design/ui-ux-pro-max
  - web-design/catalog
source: "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill"
retrieved: 2026-07-16
---
# React Performance

44 records from `react-performance.csv`. [[Web Design Brain/UI UX Pro Max/UI UX Pro Max Knowledge Index|Back to index]].

| Category | Issue | Platform | Description | Do | Don't | Severity |
|---|---|---|---|---|---|---|
| Async Waterfall | Defer Await | React/Next.js | Move await into branches where actually used to avoid blocking unused code paths | Move await operations into branches where they're needed | Await at top of function blocking all branches | Critical |
| Async Waterfall | Promise.all Parallel | React/Next.js | Execute independent async operations concurrently using Promise.all() | Use Promise.all() for independent operations | Sequential await for independent operations | Critical |
| Async Waterfall | Dependency Parallelization | React/Next.js | Use better-all for operations with partial dependencies to maximize parallelism | Use better-all to start each task at earliest possible moment | Wait for unrelated data before starting dependent fetch | Critical |
| Async Waterfall | API Route Optimization | React/Next.js | In API routes start independent operations immediately even if not awaited yet | Start promises early and await late | Sequential awaits in API handlers | Critical |
| Async Waterfall | Suspense Boundaries | React/Next.js | Use Suspense to show wrapper UI faster while data loads | Wrap async components in Suspense boundaries | Await data blocking entire page render | High |
| Bundle Size | Barrel Imports | React/Next.js | Import directly from source files instead of barrel files to avoid loading unused modules | Import directly from source path | Import from barrel/index files | Critical |
| Bundle Size | Dynamic Imports | React/Next.js | Use next/dynamic to lazy-load large components not needed on initial render | Use dynamic() for heavy components | Import heavy components at top level | Critical |
| Bundle Size | Defer Third Party | React/Next.js | Load analytics and logging after hydration since they don't block interaction | Load non-critical scripts after hydration | Include analytics in main bundle | Medium |
| Bundle Size | Conditional Loading | React/Next.js | Load large data or modules only when a feature is activated | Dynamic import when feature enabled | Import large modules unconditionally | High |
| Bundle Size | Preload Intent | React/Next.js | Preload heavy bundles on hover/focus before they're needed | Preload on user intent signals | Load only on click | Medium |
| Server | React.cache Dedup | React/Next.js | Use React.cache() for server-side request deduplication within single request | Wrap data fetchers with cache() | Fetch same data multiple times in tree | Medium |
| Server | LRU Cache Cross-Request | React/Next.js | Use LRU cache for data shared across sequential requests | Use LRU for cross-request caching | Refetch same data on every request | High |
| Server | Minimize Serialization | React/Next.js | Only pass fields that client actually uses across RSC boundaries | Pass only needed fields to client components | Pass entire objects to client | High |
| Server | Parallel Fetching | React/Next.js | Restructure components to parallelize data fetching in RSC | Use component composition for parallel fetches | Sequential fetches in parent component | Critical |
| Server | After Non-blocking | React/Next.js | Use Next.js after() to schedule work after response is sent | Use after() for logging/analytics | Block response for non-critical operations | Medium |
| Client | SWR Deduplication | React/Next.js | Use SWR for automatic request deduplication and caching | Use useSWR for client data fetching | Manual fetch in useEffect | Medium-High |
| Client | Event Listener Dedup | React/Next.js | Share global event listeners across component instances | Use useSWRSubscription for shared listeners | Register listener per component instance | Low |
| Rerender | Defer State Reads | React/Next.js | Don't subscribe to state only used in callbacks | Read state on-demand in callbacks | Subscribe to state used only in handlers | Medium |
| Rerender | Memoized Components | React/Next.js | Extract expensive work into memoized components for early returns | Extract to memo() components | Compute expensive values before early return | Medium |
| Rerender | Narrow Dependencies | React/Next.js | Specify primitive dependencies instead of objects in effects | Use primitive values in dependency arrays | Use object references as dependencies | Low |
| Rerender | Derived State | React/Next.js | Subscribe to derived booleans instead of continuous values | Use derived boolean state | Subscribe to continuous values | Medium |
| Rerender | Functional setState | React/Next.js | Use functional setState updates for stable callbacks and no stale closures | Use functional form: setState(curr => ...) | Reference state directly in setState | Medium |
| Rerender | Lazy State Init | React/Next.js | Pass function to useState for expensive initial values | Use function form for expensive init | Compute expensive value directly | Medium |
| Rerender | Transitions | React/Next.js | Mark frequent non-urgent state updates as transitions | Use startTransition for non-urgent updates | Block UI on every state change | Medium |
| Rendering | SVG Animation Wrapper | React/Next.js | Wrap SVG in div and animate wrapper for hardware acceleration | Animate div wrapper around SVG | Animate SVG element directly | Low |
| Rendering | Content Visibility | React/Next.js | Apply content-visibility: auto to defer off-screen rendering | Use content-visibility for long lists | Render all list items immediately | High |
| Rendering | Hoist Static JSX | React/Next.js | Extract static JSX outside components to avoid re-creation | Hoist static elements to module scope | Create static elements inside components | Low |
| Rendering | Hydration No Flicker | React/Next.js | Use inline script to set client-only data before hydration | Inject sync script for client-only values | Use useEffect causing flash | Medium |
| Rendering | Conditional Render | React/Next.js | Use ternary instead of && when condition can be 0 or NaN | Use explicit ternary for conditionals | Use && with potentially falsy numbers | Low |
| Rendering | Activity Component | React/Next.js | Use Activity component to preserve state/DOM for toggled components | Use Activity for expensive toggle components | Unmount/remount on visibility toggle | Medium |
| JS Perf | Batch DOM CSS | React/Next.js | Group CSS changes via classes or cssText to minimize reflows | Use class toggle or cssText | Change styles one property at a time | Medium |
| JS Perf | Index Map Lookup | React/Next.js | Build Map for repeated lookups instead of multiple .find() calls | Build index Map for O(1) lookups | Use .find() in loops | Low-Medium |
| JS Perf | Cache Property Access | React/Next.js | Cache object property lookups in hot paths | Cache values before loops | Access nested properties in loops | Low-Medium |
| JS Perf | Cache Function Results | React/Next.js | Use module-level Map to cache repeated function results | Use Map cache for repeated calls | Recompute same values repeatedly | Medium |
| JS Perf | Cache Storage API | React/Next.js | Cache localStorage/sessionStorage reads in memory | Cache storage reads in Map | Read storage on every call | Low-Medium |
| JS Perf | Combine Iterations | React/Next.js | Combine multiple filter/map into single loop | Single loop for multiple categorizations | Chain multiple filter() calls | Low-Medium |
| JS Perf | Length Check First | React/Next.js | Check array lengths before expensive comparisons | Early return if lengths differ | Always run expensive comparison | Medium-High |
| JS Perf | Early Return | React/Next.js | Return early when result is determined to skip processing | Return immediately on first error | Process all items then check errors | Low-Medium |
| JS Perf | Hoist RegExp | React/Next.js | Don't create RegExp inside render - hoist or memoize | Hoist RegExp to module scope | Create RegExp every render | Low-Medium |
| JS Perf | Loop Min Max | React/Next.js | Use loop for min/max instead of sort - O(n) vs O(n log n) | Single pass loop for min/max | Sort array to find min/max | Low |
| JS Perf | Set Map Lookups | React/Next.js | Use Set/Map for O(1) lookups instead of array.includes() | Convert to Set for membership checks | Use .includes() for repeated checks | Low-Medium |
| JS Perf | toSorted Immutable | React/Next.js | Use toSorted() instead of sort() to avoid mutating arrays | Use toSorted() for immutability | Mutate arrays with sort() | Medium-High |
| Advanced | Event Handler Refs | React/Next.js | Store callbacks in refs for stable effect subscriptions | Use useEffectEvent for stable handlers | Re-subscribe on every callback change | Low |
| Advanced | useLatest Hook | React/Next.js | Access latest values in callbacks without adding to dependency arrays | Use useLatest for fresh values in stable callbacks | Add callback to effect dependencies | Low |
