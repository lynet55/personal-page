# Control systems and maths

How to draw block diagrams, signals, equations and response plots in the Physical Intuitions figure style. The goal is Simulink-level clarity, so a reader can trace every signal from source to sink, drawn with the calm look of the rest of the system. Everything here uses the tokens in `tokens.json`. No new colours.

---

## 1. Toolchain

| Job | Tool | Notes |
| --- | --- | --- |
| Maths inside figures | **MathJax 3, SVG output** (`tex-svg.js`) | Turns LaTeX into vector paths, so figures export as self-contained SVG. Maths colour inherits `currentColor`. |
| Maths in the blog text | **KaTeX** (or MathJax if the blog already has it) | Fast inline rendering in posts. Use the same LaTeX macros as in figures. |
| System models and responses | **python-control** (`import control as ct`) + **NumPy** | `ct.tf`, `ct.ss`, `ct.feedback`, `ct.step_response`, `ct.frequency_response`, `ct.stability_margins`, `ct.pole`, `ct.zero`. `scipy.signal` is an acceptable fallback. |
| Plots | **matplotlib** with the Physical Intuitions figure style below, saved as SVG | Use `mathtext` for labels (`r"$\omega_n$"`). Turn on `text.usetex` only when a full LaTeX install is available. |
| Block diagrams | **Hand-written SVG** following §3 (best for AI generation), or **schemdraw** (`schemdraw.dsp`: `Box`, `Sum`, `Arrow`, `Dot`, `Line`) styled with the tokens | One diagram per figure. |
| Paper or PDF versions | **TikZ** (`positioning`, `arrows.meta`) with the same colours defined via `\definecolor` | Optional: only when a post also goes out as a PDF. |

### matplotlib style (`quietfigures.mplstyle`)

```
figure.facecolor: eaf2fb
axes.facecolor:   eaf2fb
savefig.facecolor: eaf2fb
axes.edgecolor:   0f1b2d
axes.linewidth:   1.0
axes.spines.top:  False
axes.spines.right: False
axes.grid:        True
axes.grid.axis:   y
grid.color:       bfd1e6
grid.linewidth:   1.0
axes.prop_cycle:  cycler('color', ['1d5fd1', '0f2e5c', '7fa6d6', 'b4c6dc'])
lines.linewidth:  2.0
font.family:      sans-serif
font.sans-serif:  Source Sans 3, Helvetica Neue, Arial
mathtext.fontset: cm
font.size:        12
axes.labelcolor:  3d4e66
xtick.color:      56677f
ytick.color:      56677f
xtick.labelsize:  11
ytick.labelsize:  11
legend.frameon:   False
svg.fonttype:     none
```

`svg.fonttype: none` keeps text as live, editable text in the SVG. Title, subtitle, meta and source line are added in the figure frame (HTML or SVG), not with `plt.title`.

## 2. Maths typography

- **Signals** are lowercase italics: \(r\) reference, \(e\) error, \(u\) control input, \(d\) disturbance, \(n\) noise, \(y\) output, \(y_m\) measured output, \(x\) state.
- **Domain is consistent within a figure**: time \(r(t)\) or Laplace \(R(s)\) (capitals), never mixed. Discrete time uses \(r[k]\) and \(z\).
- **Systems** are capitals with their argument: \(G(s)\) plant, \(C(s)\) controller, \(H(s)\) sensor, \(F(s)\) prefilter. State space is \((A, B, C, D)\) in upright capitals.
- **Vectors and matrices** are bold: \(\mathbf{x}\), \(\mathbf{K}\). Dimensions go in the label: \(\mathbf{u} \in \mathbb{R}^2\).
- Maths renders in ink. A highlighted signal's symbol takes `signal` colour (`\color{#1d5fd1}{e}`), as does its wire.
- **Size**: inline maths matches the `label` / `body` text it sits in (12–14px). Block contents render at 16px. A display equation renders at 18–20px.
- **At most one display equation per figure**, left-aligned, with its number on the right in `meta` style (`EQ. 2`).
- Keep the LaTeX simple: `\frac`, sub/superscripts, Greek letters, `\mathbf`, `\dot{x}`. No `\displaystyle` stacks taller than about 48px inside blocks.

## 3. Block diagrams (Simulink-style)

**Layout**
- The forward path runs left to right on one horizontal centre line. Feedback paths return **below**, right to left, with right-angled wires. Feedforward paths and disturbances come in **from above**.
- Everything snaps to a 16px grid. Every wire segment is at least 32px long, so its arrowhead and label have room.
- Wires never cross blocks. If two wires must cross, the later one gets a 6px gap (no hop arcs).

**Elements**

| Element | Drawing |
| --- | --- |
| Block (system) | Rectangle, `canvas` fill, 1px `ink` outline, `radius-1`, height 48, width ≥ 96. Contents: LaTeX centred at 16px. Name (`Controller`, `Plant`) below the block in `label` / `ink-2`. |
| Gain | Triangle pointing in the signal direction, 1px `ink` outline, LaTeX gain inside (\(K_p\)). |
| Integrator / delay | Ordinary block containing \(\frac{1}{s}\) or \(z^{-1}\). |
| Summing junction | Circle, r = 12, 1px `ink` outline, empty inside. Signs (`+`, `−`) in `label` style placed outside the circle **at the quadrant where each wire enters**. Always show every sign. |
| Branch (takeoff) point | Filled `ink` dot, r = 3.5. A wire that splits without a dot is not allowed. |
| Saturation / nonlinearity | Block with a tiny 1px `ink` sketch of the curve inside, no text. |
| Source / sink | No box. The wire simply starts or ends, and its signal label sits at the free end. |

**Signals (wires)**

| Signal | Stroke |
| --- | --- |
| Scalar signal | `ink`, `stroke-signal` 1.5px, solid triangular arrowhead at the end |
| The signal the title is about | `signal` colour, `stroke-mark` 2px, symbol also in `signal` colour |
| Vector or bus signal | `stroke-vector` 3px plus a short 45° slash with its dimension (`/3`) in `tick` style, as in Simulink's signal-width display |
| Disturbance, noise, reference model | `ink-3`, 1.5px, dashed with `dash-aux` |
| Discrete-time signal | As scalar, plus a small hollow circle at the sampler and \(T_s\) noted next to it |

- **Every wire carries a label**: its LaTeX symbol, centred **above** a horizontal segment (left of a vertical one), 4px clear of the line. Repeating a label on both sides of a branch is not needed.
- One arrowhead per wire, at the receiving end only.
- At most ~8 blocks per figure. A bigger system becomes an overview (subsystems as blocks) plus a zoomed figure, with a `panel` region around the subsystem and a `meta` label (`SUBSYSTEM — OBSERVER`).

## 4. Response plots

Same rules as Charts in the README, plus:

- **Step response**: the setpoint is a dashed `ink-3` line labelled \(r\). The settling band (±2% unless stated otherwise) is a `panel` band. Annotate at most two of overshoot, rise time \(t_r\) and settling time \(t_s\), using leader lines. Time axis in seconds starting at 0.
- **Bode**: magnitude (dB) above phase (°), sharing a log-frequency x axis in rad/s (or Hz, stated). Gridlines at decades. Mark the gain crossover and phase margin with one `ink-3` vertical guide and a short label (\(\varphi_m = 52^\circ\)).
- **Pole–zero / root locus**: equal aspect ratio. Poles are `×`, zeros are `○`, 1.5px. The imaginary axis is a 1px `ink` line, and the stability boundary (left half-plane) may be shaded `panel`. Loci in `context` with the operating point in `signal`.
- **Nyquist**: equal aspect. Mark the critical point \(-1\) with a small `ink` `+` and label it.
- **Multiple responses**: the design being discussed is in `signal`, alternatives in `context` or `data-2`, each labelled directly with its parameter (\(\zeta = 0.4\)).

## 5. Asking an AI for a control figure

```
Make FIG. [n] in the Physical Intuitions figure style (read README.md and Control.md).
Type: block diagram / step response / Bode / pole-zero
System: [e.g. G(s) = 1/(s^2 + 0.8 s + 1), PI controller Kp = 2, Ki = 0.5, unity feedback]
Point it should make: [one sentence]
Highlight: [the signal or curve the title is about]
Compute responses with python-control, plot with the quietfigures.mplstyle, maths with MathJax SVG.
Deliver: SVG + alt text (+ the Python used, so I can rerun it)
```

## 6. Control figure checklist

- [ ] Every wire has an arrowhead and a LaTeX label. Every summing junction shows all its signs.
- [ ] Forward path left → right, feedback below, disturbances from above, right-angled wires.
- [ ] Branch points have dots. Vector signals are thick with a `/n` width marker.
- [ ] Exactly one highlighted signal or curve, in `signal`, matching the title.
- [ ] Time vs Laplace domain is consistent. Units are on every plot axis.
- [ ] The numbers come from python-control, not from eyeballing, and the script is saved with the figure.
