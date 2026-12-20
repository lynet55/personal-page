# GroupedBars

Small multiples of vertical bars, one panel per category, with one shared legend above and hatched comparison series.

- `facet:` makes one panel per value; `series:` the bars within a panel; `columns:` panels per row.
- `share_y: true` keeps panels comparable; set `ymax` for percentages.
- The highlighted series is solid signal blue; the second is diagonal hatching, the third a ring lattice, the rest dots.
- Use a `ylabel_column` in the CSV when panels have different units (one view per unit is clearer).

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: panels
type: vbar
tag: grouped results
title: Ours is first in every environment
data: panels.csv
series: model
facet: panel
y: value
ylabel_column: ylabel
highlight: Ours
columns: 3
share_y: true
ymax: 100
height: 200
source: "Illustrative data"
caption: "Small multiples with one shared legend above. Non-highlighted series are hatched, so they separate without extra colours."
```
