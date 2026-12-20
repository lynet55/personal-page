# Physical Intuitions

Physical Intuitions is the house style for technical reports that explain how physical and learning systems work: SLAM, sonar, vehicle dynamics, control and learned policies. A report is a calm, editorial page, set in a serif for headings and a humanist sans for text, with figures that look as if they came from a carefully made paper but that the reader can move, hover and switch. The look borrows the quiet of research-lab blogs, the frosted glass of product pages and the hatching of printed scientific figures, and it is its own identity: never use another organisation's name, logo or layouts.

**This document is the spec an AI (or a person) follows when writing a report.** Read it before making the first page. The tokens are the exact values; the modules (Components) show each building block running the real library; the kit (`kit/`) is that library's theme.

---

## 1. Principles

1. **One figure, one point.** Every figure has a single takeaway and its title says it as a claim: "Short baselines stretch the uncertainty into a long sliver", never "Triangulation".
2. **Quiet by default, loud on purpose.** Everything is ink, blue-grey or `context`. Only the thing the title is about gets `signal`.
3. **Let the reader push on it.** Where a parameter changes the picture, give it a slider and a live readout. Interaction is for building intuition, not decoration: every control must change something the caption talks about.
4. **Equations drive the drawing.** Interactive figures compute from the same formulas as the text, so what the reader sees is the model, not an animation of it.
5. **Honest numbers.** Units always, sources always, made-up data labelled "Illustrative data" or "Synthetic". State what is measured, what is derived (†) and what is assumed (‡).
6. **Colour lives in the glass, not in the data.** Violet and magenta blooms appear only in the header and the hero band. Figures stay in the blue palette.

## 2. The page

```
┌ HEADER (sticky, frosted glass with a soft bloom) ─────────────────────────┐
│ Physical Intuitions                                                        │
└────────────────────────────────────────────────────────────────────────────┘
  hero band: violet / magenta / blue bloom + grain, fades out by 440px
  Report title                                   ← report-h1, serif 54px
  NOVEMBER 2026 · AUTHOR                         ← figure-meta, mono uppercase
  Lede paragraph                                 ← report-lede, 21px, ink-2
  ─ KEY FINDINGS ─                               ← 2px ink rule, 3–5 claims, each pointing to a figure
  Contents (side column from 1100px)             ← sticky, 220px
  ─────────────────
  Section heading                                ← report-h2, 1px rule above, 72px space
  Text, figures, tables, equations               ← 720px column
  Appendix (collapsed)
```

- Background `page` (#f7f6fc). Text column `column` (720px); page `page-max` (1120px) with a sticky contents column from 1100px wide.
- The header is glass (`glass`, `glass-blur`, `glass-line`) with its own bloom. Once the reader scrolls past the hero it becomes nearly solid with a `rule` line, so nothing coloured sits next to a figure.
- Headings and figure references are numbered automatically; cross-references read "Fig. 3", "Table 1".

## 3. Anatomy of a figure

```
╭ plate: canvas, faint dot lattice + light grain, radius-plate ─────────────╮
│ FIG. 03 — TRIANGULATION                     ← figure-meta, ink-3          │
│ Short baselines stretch the uncertainty     ← figure-title, serif 26px    │
│ Top view; each wedge is a noisy ray         ← figure-subtitle, ink-2      │
│ ╭ glass control bar: view toggles, sliders ╮                              │
│ ■ legend, above the plot, shared by small multiples                       │
│ [ drawing ]                                                               │
│ ╭ glass readouts: live values ─────────────╮                              │
│ Source: …                       Physical Intuitions   ← mono, ink-3       │
╰───────────────────────────────────────────────────────────────────────────╯
Fig. 3: caption, below the plate: what to look at first, what to try.
```

- **Title** is a claim, sentence case, no full stop, at most two lines. **Subtitle** says what is measured and in which unit.
- **Caption** sits outside the plate, starts with an italic "Fig. N:", and tells the reader what to look at and what to try ("Shrink the baseline…").
- **Source line** always: data file, paper, or "Drawn from the equations above".

## 4. Colour

Cool, monochrome blue. Differences come from **lightness and texture**, not from more hues.

- `signal` marks the subject of the title: one series, one bar, one block, one wire. Comparison series: `data-2`, then `data-3`; beyond three, `context`.
- **Bars beyond the highlighted one are hatched**, not coloured: diagonal hatching in `hatch` on `hatch-tint-1`, then a lattice of small open circles on `hatch-tint-2`, then fine dots on canvas. The hatch is clear and thin (`stroke-hatch`), the ground tint barely visible.
- `accent-violet` and `accent-magenta` exist only as blooms under glass (header, hero band). Never on data, text or wires.
- Cost maps and intensities use the `seq-1`…`seq-5` ramp, darker = more.
- Every series carries a direct label or a legend entry; colour is never the only cue.

## 5. Typography

Three families, all free: **Newsreader** (serif, Google Fonts) for the report title, section headings and figure titles, light weight (400); **Source Sans 3** (sans, Google Fonts) for text, labels and sub-headings; the **system monospace** for meta lines, ticks, readouts, tensor shapes and source lines. Newsreader stands in for a commercial serif; swap the `serif` family if you license one.

Maths is LaTeX, rendered by MathJax: inline `$…$`, display `$$…$$`. Notation follows Fossen / SNAME for vehicles (body frame {b}, NED frame {n}, `\mathbf{}` vectors, `\boldsymbol{}` Greek vectors) and the house notation registry for learning symbols. Axis labels in figures are LaTeX too, set in italic serif.

## 6. Texture and line

- **Plates** carry a faint `hatch` dot lattice (14px pitch) and a light grain: paper, not screen.
- **Lines are slim**: grid `stroke-grid` dotted (`dash-grid`), axis `stroke-axis` with tick marks, series `stroke-series`, highlight `stroke-signal`. Axis labels in italic serif, ticks in mono.
- **Static fills** (bars, bands, diagram bodies) get a barely hand-drawn edge. Lines, points and anything that moves stay crisp.
- **Curvature** is shown with wire grids: a curved surface is drawn as a mesh of its own coordinate lines in `hatch`, the far side faint.
- Hairline rules, not boxes or shadows; `shadow-tip` is the only shadow.

## 7. Interaction

- **Hover** (or tap) a mark: it stays, the rest fade to 35%, and a small glass tooltip shows its value. Line charts show a vertical readout.
- **Sliders** sit in the glass control bar with their unit; every slider that changes a number also updates a readout below the plot.
- **View toggles** switch between versions of one figure (before/after, cost/weight, three tasks). Use them instead of making near-duplicate figures.
- 3-D scenes rotate by dragging; videos load when scrolled into view, play muted and loop.

## 8. The modules

| Module | Figure type | Use |
| --- | --- | --- |
| ReportPage | page shell | Header, hero, title, lede, key findings, sections |
| LineChart | `line` | Series over x, one highlighted |
| BarChart | `bar` | Ranked categories, one highlighted |
| GroupedBars | `vbar` | Small multiples with a shared legend and hatched series |
| SignalStack | `stack` | Control and learning stacks: blocks, named signals, tensor shapes |
| Scene3D | `scene` | Frames, cameras, rays, trajectories, wire-grid surfaces |
| InteractiveGeometry | `plane` | 2-D geometry from formulas, sliders, readouts, solver paths, ray casting |
| DataTable | Markdown table | Comparisons and cheat sheets |
| Equation | `$$…$$` | Display maths |
| BlockDiagram | `stack` | Control loops: transfer functions, junctions, feedback |
| FlowDiagram | `stack` | Left-to-right pipelines with rates and signal sizes |
| StepResponse | `plane` | Step responses with a settling band and live metrics |
| Autoencoder | `stack` | Encoder–decoder networks with tensor shapes |
| LatentSpace | `plane` | Latent codes by class, with interpolation |
| StatCallout | HTML `div.stats` | Up to three headline numbers |
| Solution | HTML `details.sol` | Worked answers folded under a problem |

Every module runs the kit; diagrams follow **Control.md** and **ML.md** for notation.

## 9. Making a report

`kit/` holds the theme (`report.css`, `charts.js`, `template.html`); the builder and exporter (`build.py`, `export.py`) are in the repository, github.com/lynet55/bb_theme:

1. Write `posts/<name>/post.md`: front matter (`title`, `date`, `summary`, `findings`), Markdown text, and one fenced `figure` block per figure. CSV data goes in `data/`.
2. `python build.py posts/<name>` writes one self-contained HTML page.
3. `python export.py <page> --fig <id> --format pdf --diagram-only` exports a figure for LaTeX: vector PDF on `paper` (white), no plate.

Each module's guide shows its figure block. Start from the closest module and change the data, not the style.
