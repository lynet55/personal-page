# ReportPage

The page shell of a report: glass header with a bloom, hero band, serif title, byline, lede, key findings and numbered sections.

- Front matter of `post.md` fills it: `title`, `date`, `summary` (the lede), `findings` (3–5 claims, each ending with a figure reference such as `(@fig:loop)`).
- Sections are `##` headings with an id (`## Drift {#drift}`); they are numbered and listed in the contents column.
- A heading marked `{.collapsed}` becomes a collapsed appendix.
- The bloom and grain stay in the top 440px; the header turns nearly solid once the reader scrolls.

```
---
title: "Visual SLAM: the geometry, and the tricks that make it work"
date: November 2026
summary: >
  A camera moving through an unknown place has to work out where it is and what the place looks like.
findings:
  - "Drift is unavoidable without loop closure (@fig:loop)."
---

## What SLAM solves {#problem}
```
