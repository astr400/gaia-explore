# Scene contract

Owner of what the viewer sees. Pedagogy prompt: [`plan/gaia_multiscale_video.md`](plan/gaia_multiscale_video.md). Spoken clock: [`narration/script.md`](narration/script.md). Physics and sample claims stay in https://github.com/astr400/gaia-data-science (read-only from here).

## Anchor

Keep the target identity

\[
M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10
\]

at the top right, at ~50% opacity, from the first content scene through the legend. The live Dash math strip may carry the same line at full opacity during exploration; future Manim scenes should match this corner placement.

## Colors

One meaning per color for the whole sequence (Dash annotations and future Manim):

| Terms | Color |
| --- | --- |
| Geometry / distance (\(r\), \(d\), \(\varpi\), XYZ axes) | yellow |
| Photometry (\(G\), BP−RP, \(M_G\)) | red |
| Selection cuts (poe, RUWE, \(|b|\), colour error) | blue |
| Calculus / identities (\(\log\), \(=\), moduli) | white |

A cut that removes stars should not invent a new stellar class on screen — show \(N\) falling and the density thinning.

## Dash vs Manim

- **Now:** Plotly Dash (`uv run dash`) owns interactive CMD + Galactic XYZ rotate/scale; beat recorder appends to `narration/script.md`.
- **Later:** Manim scenes may re-enact the same seven panels; follow https://github.com/astr400/astro-manim for clock / caption / assemble discipline. Do not start Manim files until the human asks.

## Beat list (viewer order)

1. Parent footprint — overview cloud + \(N\).
2. Absolute magnitude — CMD + corner \(M_G\) identity.
3. Tighten poe — S/N zoom; faint MS thins.
4. Parallax floor — volume shrink in XYZ.
5. Latitude / colour-error — dust / photometric noise.
6. Legend — axes, cuts, named simplifications.
7. Open questions — three labeled cards.

## Delimiters

Write parentheses and brackets plainly in future TeX scenes (avoid `\left`/`\right` pitfalls from manimgl labelled SVG).
