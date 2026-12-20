# DataTable

A Markdown pipe table, set as a report table: mono-free sans text, hairline rules, no vertical lines, no fills.

- Use for comparisons and cheat sheets that are read, not scanned for trends; trends go in a chart.
- Keep cells short; put symbols in LaTeX (`$\mathbf{R}$`) and units in the header.
- Tables are numbered "Table N" when given an id with a `table` figure block; a plain Markdown table is not numbered.

```
| Problem | You know | You solve for |
|---|---|---|
| 2D–2D | Matched pixels in two images | Rotation and the direction of translation |
```
