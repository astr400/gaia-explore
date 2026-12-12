# Gaia explore — spoken clock (draft)

ISM-style multiscale arc (overview → zooms → legend → unknowns).
Timestamps are placeholders until an external video agent locks a clock; total ~06:30.
Shape mirrors https://github.com/astr400/astro-manim `narration/script.md`.
Pack: [`../plan/upload_pack.md`](../plan/upload_pack.md). Prompt: [`../plan/gaia_multiscale_video.md`](../plan/gaia_multiscale_video.md). Record more beats from `uv run dash`.

## Scene 1: Parent footprint
**Scene Duration:** 00:00 - 00:50 (placeholder)

### Subtitle 01
* **Timestamp:** `00:00 - 00:50`
* **On-Screen Subtitle:** "A representative local parent"
* **Visual Action (Dash / external video agent):**
  * Baseline-like cuts: poe≥10, RUWE≤1.4, colour-error≤0.05; 3D Galactic XYZ of the retained cloud; live \(N\sim 2.7\times 10^{5}\) after quality filters.
* **Narration:** "We start from a representative draw across the Gaia source catalogue: quality cuts define who remains, but the draw is not a complete luminosity function."

## Scene 2: Absolute magnitude
**Scene Duration:** 00:50 - 01:40 (placeholder)

### Subtitle 01
* **Timestamp:** `00:50 - 01:40`
* **On-Screen Subtitle:** "Distance modulus to M_G"
* **Visual Action (Dash / external video agent):**
  * CMD density: \(M_G\) (bright up) versus BP−RP; corner or math strip shows \(M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10\).
* **Narration:** "Parallax turns apparent G into absolute magnitude: M_G equals G plus five log ten of parallax in milliarcseconds, minus ten."

## Scene 3: Tighten parallax S/N
**Scene Duration:** 01:40 - 02:30 (placeholder)

### Subtitle 01
* **Timestamp:** `01:40 - 02:30`
* **On-Screen Subtitle:** "Raise ϖ over sigma ϖ"
* **Visual Action (Dash / external video agent):**
  * Raise poe min (for example 10 → 30); watch \(N\) fall and the faint main sequence thin.
* **Narration:** "Tightening parallax signal-to-noise prefers nearby, bright stars — a Malmquist-like selection that reshapes who appears on the diagram."

## Scene 4: Parallax floor / volume
**Scene Duration:** 02:30 - 03:20 (placeholder)

### Subtitle 01
* **Timestamp:** `02:30 - 03:20`
* **On-Screen Subtitle:** "Volume limit d = 1000 / ϖ"
* **Visual Action (Dash / external video agent):**
  * Set \(\varpi\) min to 10 mas (\(d < 100\) pc); scale the 3D cloud so the volume shrink is obvious.
* **Narration:** "A parallax floor is a volume limit: distance in parsecs is a thousand over parallax in milliarcseconds, so the three-dimensional cloud contracts."

## Scene 5: Latitude and colour error
**Scene Duration:** 03:20 - 04:10 (placeholder)

### Subtitle 01
* **Timestamp:** `03:20 - 04:10`
* **On-Screen Subtitle:** "Dust and photometric noise"
* **Visual Action (Dash / external video agent):**
  * Raise \(|b|\) min and/or tighten \(\sigma_{\mathrm{BP-RP}}\); red/faint end cleans or plane dust leaves the frame.
* **Narration:** "High latitude and tighter colour errors quiet dust and photometric noise — especially at the red, faint end — without inventing a new stellar population."

## Scene 6: Legend and simplifications
**Scene Duration:** 04:10 - 05:10 (placeholder)

### Subtitle 01
* **Timestamp:** `04:10 - 05:10`
* **On-Screen Subtitle:** "Legend: axes, cuts, biases"
* **Visual Action (Dash / external video agent):**
  * Hold a legend card: \(M_G\) vs BP−RP; Galactic XYZ; listed cuts; \(N\); note inverse-parallax distances, no extinction correction in this pass, RUWE as binary/blend proxy not mass ratio.
* **Narration:** "The legend names axes, cuts, and sample size, and it marks extreme simplifications: inverse-parallax distances, no extinction map here, and RUWE is not a mass ratio."

## Scene 7: Open questions
**Scene Duration:** 05:10 - 06:30 (placeholder)

### Subtitle 01
* **Timestamp:** `05:10 - 05:40`
* **On-Screen Subtitle:** "I'm not sure: extinction per star"
* **Visual Action (Dash / external video agent):**
  * Card: “I’m not sure — when does a per-star \(A_G\) correction change ridges more than latitude cuts?”
* **Narration:** "I'm not sure when a per-star extinction correction reshapes the ridges more than a simple high-latitude cut."

### Subtitle 02
* **Timestamp:** `05:40 - 06:05`
* **On-Screen Subtitle:** "Nobody is sure: 3D dust"
* **Visual Action (Dash / external video agent):**
  * Card: “Nobody is sure — full external 3D dust cubes are out of this sample’s scope.”
* **Narration:** "Nobody is sure how to fold a full three-dimensional dust cube into this representative draw without a new selection story."

### Subtitle 03
* **Timestamp:** `06:05 - 06:30`
* **On-Screen Subtitle:** "I'm not sure: XP / time domain"
* **Visual Action (Dash / external video agent):**
  * Card: “I’m not sure — how XP spectra and epoch light curves would re-rank these CMD features.”
* **Narration:** "I'm not sure how XP spectra and epoch light curves would re-rank the features we just tuned with quality and volume cuts."
