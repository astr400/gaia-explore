# Narration — plan

Spoken order for the **ISM-style multiscale** arc. Clock draft: [`script.md`](script.md). Checks: [`rubric.md`](rubric.md). Visual contract: [`../SCENE.md`](../SCENE.md). Agent prompt: [`../plan/gaia_multiscale_video.md`](../plan/gaia_multiscale_video.md).

Data: gaia-data-science POC parent (`01-poc-hr-diagram`). Explorer: `uv run dash`. Structure model: https://github.com/astr400/astro-manim. Content: https://github.com/astr400/gaia-data-science.

| Spoken Scene | Panel | Dataset lever | Mathematics / claim |
| --- | --- | --- | --- |
| 1. Parent footprint | Galaxy overview | baseline-like cuts; 3D / sky | representative `random_index` idea (stated, not TAP jargon); \(N\) |
| 2. Absolute magnitude | Distance / \(M_G\) | show \(M_G\) on CMD | \(M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10\) |
| 3. Tighten \(\varpi/\sigma_\varpi\) | S/N zoom | raise poe slider | Malmquist / S/N selection |
| 4. Parallax floor | Volume zoom | \(\varpi\) min + 3D volume shrink | \(d_{\mathrm{pc}} = 1000/\varpi\) |
| 5. Latitude / colour-error | Dust / photometry | \(|b|\) and \(\sigma_{\mathrm{BP-RP}}\) | dust / photometric noise on the red/faint end |
| 6. Legend and simplifications | Legend | on-screen legend of axes, cuts, biases | inverse-parallax, RUWE ≠ \(q\), no wholesale catalogue |
| 7. Open questions | Unknowns | coda / deferred list | three labeled “I’m not sure” / “nobody is sure” |

Target spoken length ~5–7 minutes. Timestamps in `script.md` are placeholders until a Manim clock exists; keep them internally consistent.

Deferred: Manim scenes, TTS, assemble-spoken (see astro-manim for that pipeline).
