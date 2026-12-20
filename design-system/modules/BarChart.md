# BarChart

Horizontal bars for ranked categories, sorted, with the one the title is about in signal blue.

- Bars start at zero; give the unit with `unit:`.
- Long labels are shortened on narrow screens; keep them under about 30 characters.
- Hover fades the other bars and shows the value.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: bars
type: bar
tag: comparison
title: The depth foundation model is ahead in the hardest scene
data: success.csv
label: method
value: value
unit: "%"
highlight: Depth foundation model
source: "Illustrative data"
caption: "Horizontal bars, sorted, one highlighted. Hover a bar for its value."
```
