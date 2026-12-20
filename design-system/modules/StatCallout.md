# StatCallout

A row of up to three headline numbers, for when one striking figure says more than a chart.

- Plain HTML in the Markdown: a `div.stats` holding up to three `div.stat`; mark the one the section is about `stat lead` (signal-text).
- Each stat: `div.stat-n` (40px semibold, tabular figures, with its unit), `div.stat-l` (what it counts), `div.stat-s` (source, mono).
- Columns are divided by 1px `rule` hairlines; no boxes or backgrounds.
- Provide: up to three numbers with units, a short label each, a source each.

```html
<div class="stats">
<div class="stat lead"><div class="stat-n">12.4×</div><div class="stat-l">fewer training steps to 90% success</div><div class="stat-s">Fig. 1, illustrative</div></div>
<div class="stat"><div class="stat-n">0.31 m</div><div class="stat-l">mean position error after a 60 s GNSS outage</div><div class="stat-s">Simulated</div></div>
</div>
```
