---
tags:
  - web-design/notebooklm
  - research/citations
  - quality-gate
source: "https://github.com/serenakeyitan/citation-check-skill"
retrieved: 2026-07-16
---
# Citation Verification Gate

Derived from the linked `citation-check-skill` at commit `b9deb7077099f56b05c9b6ecea744c2ca0a6d324`.

## Two modes

- **Search verification:** validate claims against authoritative web sources, preferably the original study, report, dataset, filing, or official announcement.
- **Document-only verification:** treat the supplied notebook sources as the entire factual universe; anything not traceable to them is “Not in Source.”

## Deterministic two-pass method

### Pass 1 — extract claims only

Read the entire deck and freeze a numbered claim list. Capture statistics, comparisons, temporal assertions, attributions, causal claims, existence claims, rankings, and quotations. Record slide and element location. Do not verify yet.

### Pass 2 — verify only

Verify the frozen claim list sequentially. Do not silently add or remove claims during this pass. For every claim, confirm that the source exists, addresses the topic, and supports the exact wording or value.

## Status vocabulary

| Status | Meaning |
|---|---|
| Verified | Exact match or faithful paraphrase supported by an authoritative source |
| Numerical Error | Number, unit, rounding, significant figures, or direction differs |
| Unverified | No adequate authoritative source was found |
| Hallucination | The claim contradicts the source or is fabricated |
| Misleading | Technically related evidence is presented without material context |
| Citation Not Found | The named paper, report, or source cannot be located |
| Not in Source | In document-only mode, the claim cannot be traced to supplied material |

## Numerical discipline

Use the source’s exact value and units when precision matters. Rounding is acceptable only when the source itself offers that approximation or the deliverable explicitly defines a justified rounding policy. Record source value, claimed value, deviation, and location.

## Visual verification

For every chart or table:

1. Extract every visible value, unit, axis, scale, legend, and time range.
2. Locate the authoritative source or the exact location in the supplied documents.
3. Compare value by value.
4. Flag truncated axes, 3D distortion, omitted uncertainty, mismatched time ranges, and cherry-picked subsets.

## Shipping rule

A deck passes only when all material factual claims are verified or explicitly labeled as opinion/hypothesis. Failed items must be corrected, removed, qualified, or regenerated—and the updated deck must be checked again.

The original skill and its JSON report schema are retained in `Web Design Brain/Sources/_data/notebooklm/citation-check-skill/`.
