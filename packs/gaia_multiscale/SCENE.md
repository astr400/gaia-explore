# Scene contract

Owner of what the viewer sees. Pedagogy prompt: [`pedagogy.md`](pedagogy.md). Spoken clock: [`script.md`](script.md). Pack handoff: [`README.md`](README.md). Physics and sample claims stay in https://github.com/astr400/gaia-data-science (read-only from here).

## Anchor

Keep the target identity

\[
M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10
\]

at the top right, at ~50% opacity, from the first content scene through the legend. The live Dash math strip may carry the same line at full opacity during exploration; the external video agent should match this corner placement.

## Colors

One meaning per color for the whole sequence (Dash annotations and the external video cut):

| Terms | Color |
| --- | --- |
| Geometry / distance (\(r\), \(d\), \(\varpi\), XYZ axes) | yellow |
| Photometry (\(G\), BP−RP, \(M_G\)) | red |
| Selection cuts (poe, RUWE, \(|b|\), colour error) | blue |
| Calculus / identities (\(\log\), \(=\), moduli) | white |

A cut that removes stars should not invent a new stellar class on screen — show \(N\) falling and the density thinning.

## Explorer vs video agent

- **Explorer:** Plotly Dash (`uv run dash`) owns interactive CMD + Galactic XYZ rotate/scale; use it to find visually interesting controls; beat recorder appends cut snapshots to this pack’s `script.md` + `controls.jsonl`.
- **Video:** An **external** agent renders the seven panels from **this pack directory** (instructions [`video_gen.md`](video_gen.md)). Follow https://github.com/astr400/astro-manim for clock / caption discipline only. In-repo Manim/TTS is archival, not the product path.

## Beat list (viewer order)

1. Parent footprint — overview cloud + \(N\).
2. Absolute magnitude — CMD + corner \(M_G\) identity.
3. Tighten poe — S/N zoom; faint MS thins.
4. Parallax floor — volume shrink in XYZ.
5. Latitude / colour-error — dust / photometric noise.
6. Legend — axes, cuts, named simplifications.
7. Open questions — three labeled cards.

## Delimiters

Write parentheses and brackets plainly in TeX-based scene tools (avoid `\left`/`\right` pitfalls from manimgl labelled SVG).
