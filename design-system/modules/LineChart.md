# LineChart

A line chart of one or more series over a shared x, with one series highlighted in signal blue.

- Highlight the series the title is about (`highlight:`); the rest go to context colours.
- Label series directly or with the legend above; never by colour alone.
- Options: `xlog`/`ylog`, `views:` (e.g. a Cost and a Weight view), `hlines`, `xlabel`/`ylabel`.
- Hover shows a vertical readout of every series at that x.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: line
type: line
tag: learning curves
title: A pretrained encoder reaches 90% success in a fifth of the steps
subtitle: Success rate over training, illustrative data
data: curves.csv
x: step
y: value
series: method
highlight: Pretrained encoder
xlabel: Training step (thousands)
ylabel: Success rate
height: 260
source: "Illustrative data"
caption: "One highlighted series in signal blue; the others in context colours with direct labels. Hover to read values."
```
