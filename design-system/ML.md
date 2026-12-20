# Machine learning diagrams

How to draw neural networks, images, autoencoders, latent spaces and probabilistic models in the Physical Intuitions figure style. These rules extend **Control.md**: the same wires, arrowheads, LaTeX labels, summing junctions (used here for residual additions) and one-highlight rule apply. A figure can mix both, for example a learned controller inside a feedback loop.

---

## 1. Toolchain

| Job | Tool |
| --- | --- |
| Architecture diagrams | Hand-written SVG following §2–§4 (best for AI generation). PlotNeuralNet (TikZ) only for PDF versions, restyled **flat** (no 3D boxes). |
| Sample images and reconstructions | PyTorch or torchvision, NumPy, matplotlib `imshow` with `interpolation="nearest"`, saved as PNG and embedded at a fixed size |
| Latent-space plots | scikit-learn (PCA, t-SNE), umap-learn, or the raw 2-D latent; plotted with matplotlib using `quietfigures.mplstyle` (Control.md §1) |
| Heatmaps, attention, confusion matrices | matplotlib `imshow` with the `seq-*` ramp as a `ListedColormap` |
| Maths | MathJax 3 SVG, same rules as Control.md §2 |

## 2. Notation

| Thing | Symbol |
| --- | --- |
| Input / reconstruction | \(x\), \(\hat{x}\) |
| Latent code | \(z\), with dimension \(z \in \mathbb{R}^{d}\) |
| Encoder / decoder | \(q_\phi(z \mid x)\) or \(f_\phi\); \(p_\theta(x \mid z)\) or \(g_\theta\) |
| Mean / std of a latent | \(\mu\), \(\sigma\) |
| Noise | \(\varepsilon \sim \mathcal{N}(0, I)\) |
| Weights, hidden state, tokens | \(W\), \(h\), \(t_1 \dots t_n\) |
| Loss | \(\mathcal{L}\), with named terms \(\mathcal{L}_{\text{rec}}\), \(\mathcal{L}_{\text{KL}}\) |

**Tensor shapes** go under the block in `tick` style (the system monospace, `ink-3`), channels last, with × not x: `64 × 64 × 3`, `256`, `16 × 512`. A batch dimension is omitted unless it is the point.

## 3. Elements

All shapes are flat 2-D. No 3-D cuboids, no perspective stacks, no drop shadows.

| Element | Drawing |
| --- | --- |
| **Image (data)** | Square, fixed size (64, 72 or 96px), 1px `rule` outline, `radius-0`. A real sample (PNG, nearest-neighbour) when available. Otherwise a pixel grid in the `seq-*` ramp. Label above (\(x\), \(\hat{x}\)) and shape below. Images are the only pictures allowed inside figures, because they are data. |
| **Layer / module** | Rectangle, `canvas` fill, 1px `ink` outline, `radius-1`, LaTeX or short name inside, shape below. Height may encode spatial size and width may encode channel count, but only if the figure says so. |
| **Encoder (downsampling)** | Trapezoid that narrows in the direction of flow (tall side towards the input), 1px `ink` outline. |
| **Decoder (upsampling)** | Mirror trapezoid that widens in the direction of flow. |
| **Latent vector** | A column of square cells (16px each, 4–8 cells shown), 1px `canvas` gaps. Fill is `signal` when the latent is the point of the figure, else `data-3`. Label \(z\) above, dimension below (`d = 16`). |
| **Token sequence** | A row of 16px cells with `tick` labels underneath. |
| **Stochastic node** (sampling, random variable) | Circle, r = 14, 1px `ink` outline, symbol inside (\(\sim\) or the variable). Deterministic operations stay rectangles. |
| **Observed variable** (graphical models) | Stochastic node filled `panel`. |
| **Plate** | Rectangle, 1px `ink-3` outline, `radius-2`, count (\(N\)) bottom-right in `tick`. |
| **Residual add / concat** | Summing junction from Control.md (circle r = 12) with `+` inside for add or `‖` for concat. |
| **Skip connection** | Routed **above** the main path with right angles, 1.5px `ink-3`. |
| **Stop-gradient / frozen module** | Module outline dashed with `dash-aux`, plus the word *frozen* in `tick` style below. |
| **Loss** | Display equation under the diagram (Control.md §2), or a small `panel` box with \(\mathcal{L}\) joined by dashed `ink-3` wires to the tensors it compares. |

**Wires** follow Control.md §3: left to right, 1.5px `ink`, arrowheads at the receiving end, the highlighted path in `signal`. Label a wire with its tensor (\(h_1\)) or with the operation (`conv 3×3, ↓2`, in `tick` style) above it. A noise input comes from above, dashed `ink-3`.

**Grouping**: put a `panel` region (`radius-2`) behind a sub-network with a `meta` label (`ENCODER`, `ATTENTION BLOCK × 6`). Repeated blocks are drawn once, with `× N` in the label.

## 4. Latent spaces and embeddings

- **Plot**: a square plot area (equal aspect), with axes labelled \(z_1\), \(z_2\) (or PC 1 / PC 2, UMAP 1 / UMAP 2) and no tick numbers when the scale is arbitrary. Outline in `rule`, no gridlines.
- **Points**: 3px dots, at most about 1,500 (subsample beyond that), opacity 0.7.
- **Classes**: up to four groups, coloured by **lightness** (`data-2`, `data-3`, `context`, and `signal` for the group the title is about). Each group is **labelled at its centroid** in `label` style; no legend.
- **Prior**: \(\mathcal{N}(0, I)\) is drawn as two hairline `rule` ellipses (1σ, 2σ) centred on the origin.
- **Interpolations and trajectories**: a 2px `signal` polyline with 4px dots at each step, start and end labelled. Decoded samples along the path may sit in a row of small images under the plot, joined to their points by numbers (`1`–`6`), not lines.
- **Projection honesty**: the subtitle states the method (`t-SNE, perplexity 30`). Do not imply that distances in a t-SNE or UMAP plot are meaningful.

## 5. Heatmaps, attention and feature maps

- Sequential ramp only: `canvas` → `seq-1` → `seq-2` → `seq-3` → `seq-4` → `seq-5` (light = low). No rainbow or diverging maps, except a diverging blue/navy pair around `canvas` for signed values when the figure explains it.
- Cells are square, 1px `canvas` gaps, and the axis labels are the tokens or classes in `tick` style.
- A scale bar (a thin strip of the ramp with min and max in `tick`) sits on the right, or is replaced by labelling the strongest cell directly.

## 6. Asking an AI for an ML figure

```
Make FIG. [n] in the Physical Intuitions figure style (read README.md, Control.md and ML.md).
Type: architecture / autoencoder / latent space / attention map / graphical model
Model: [e.g. VAE, 28×28 inputs, conv encoder 2 layers, d = 16, β = 4]
Point it should make: [one sentence]
Highlight: [the tensor, path or group the title is about]
Data: [real samples / embeddings file / illustrative]
Deliver: SVG + alt text (+ Python for any computed plot)
```

## 7. ML figure checklist

- [ ] Flat shapes only. Encoders narrow and decoders widen in the direction of flow.
- [ ] Every block has a name or symbol, and every tensor that matters has its shape in mono.
- [ ] Stochastic nodes are circles, deterministic operations are rectangles.
- [ ] One highlight in `signal` (the latent, a path or a class), matching the title.
- [ ] Latent plots are square, state their projection method and label clusters directly.
- [ ] Images are real samples or labelled as illustrative, at a fixed size with nearest-neighbour scaling.
