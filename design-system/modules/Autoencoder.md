# Autoencoder

An encoder–decoder network drawn as tensors and blocks, with the shape of every tensor and the bottleneck highlighted.

- Built with `type: stack`: `kind: tensor` with `dims: [C, H, W]` draws a wire-grid slab with its shape below; `sig` names it, `sub` says what it is.
- Trained blocks `style: learned`; sampled noise as a block wired in with `style: dashed`.
- Highlight the bottleneck wire (`style: hl`); mark derived sizes `basis: derived` (†) and assumed ones `basis: assumed` (‡).
- Provide: the layers, the tensor shapes and where each shape comes from. Notation: ML.md.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: vae
type: stack
tag: autoencoder
title: The encoder squeezes an image into eight numbers and the decoder rebuilds it
subtitle: "Variational autoencoder; every tensor with its shape"
width: 900
cols: 5
row_height: 150
legend: {learned: "Trained", dashed: "Sampled noise"}
nodes:
  - {id: x, kind: tensor, at: [0, 0], dims: [1, 64, 64], sig: 'x', sub: input image}
  - {id: enc, at: [1, 0], size: [120, 54], title: Encoder, sub: "4 conv, stride 2", style: learned}
  - {id: z, kind: tensor, at: [2, 0], dims: [8, 1, 1], sig: 'z', sub: "μ + σ ⊙ ε"}
  - {id: dec, at: [3, 0], size: [120, 54], title: Decoder, sub: "4 deconv", style: learned}
  - {id: xh, kind: tensor, at: [4, 0], dims: [1, 64, 64], sig: '\hat x', sub: reconstruction}
  - {id: eps, at: [2, 1], size: [110, 40], tex: '\varepsilon \sim \mathcal N(0, I)', style: prior}
wires:
  - {from: x, to: enc}
  - {from: enc, to: z, sig: '\mu,\ \sigma', shape: "2 × 8"}
  - {from: eps, to: z, style: dashed}
  - {from: z, to: dec, style: hl}
  - {from: dec, to: xh}
source: "ML.md"
caption: "Tensors are drawn as wire-grid slabs with their shape below; the bottleneck is the highlighted wire."
```
