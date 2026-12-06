# Video generation — Gaia multiscale (ISM-style)

You are generating a ~5–7 minute educational video. Do not invent a new story.
Follow the frozen spoken clock and visual contract in the public repos.

Pedagogy SSOT: [`gaia_multiscale_video.md`](gaia_multiscale_video.md). Spoken clock: [`../narration/script.md`](../narration/script.md). Visual contract: [`../SCENE.md`](../SCENE.md).

## Read first (in order)

1. https://github.com/astr400/gaia-explore/blob/main/narration/script.md
2. https://github.com/astr400/gaia-explore/blob/main/narration/plan.md
3. https://github.com/astr400/gaia-explore/blob/main/narration/rubric.md
4. https://github.com/astr400/gaia-explore/blob/main/SCENE.md
5. https://github.com/astr400/gaia-explore/blob/main/plan/gaia_multiscale_video.md
6. Pipeline model (structure only): https://github.com/astr400/astro-manim
   — `narration/script.md` beat shape, `SCENE.md` colors/anchor, `preview` / `narrate` / `assemble-spoken` idea
7. Science claims only from: https://github.com/astr400/gaia-data-science
   — Part I writeup chapters + Sample Card numbers; do not edit that repo

## Goal

Produce a viewer cut that walks:

overview → distance/M_G → S/N zoom → volume zoom → dust/photometry → legend/simplifications → open questions

Each beat must keep: Timestamp → On-Screen Subtitle → Visual Action → Narration (one narration line per visual transform).

## Visual rules (from SCENE.md)

- Corner anchor (dim): \(M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10\)
- Colors: geometry/distance = yellow; photometry = red; selection cuts = blue; calculus/identities = white
- CMD: \(M_G\) bright up vs BP−RP density
- 3D: Galactic XYZ; volume cut must visibly shrink the cloud
- When cuts thin the sample, show \(N\) falling — do not invent a new stellar class
- No TAP/ops jargon on screen or in speech (no ADQL, TOP, job status)
- Honest selection: representative `random_index` draw ≠ complete luminosity function

## Hard numbers to keep on screen when the script uses them

- \(M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10\)
- \(d_{\mathrm{pc}} = 1000 / \varpi_{\mathrm{mas}}\)
- Parent \(N \approx 2.7\times 10^{5}\) after stated quality filters (or exact Sample Card \(N\) if you cite a chapter)
- Example cuts: poe≥10 baseline; tighten poe (e.g. →30); \(\varpi\)≥10 mas → \(d<100\) pc; \(|b|\) / colour-error as in script

## Scene checklist (must match script.md)

1. Parent footprint — 3D/sky + \(N\); representative draw
2. Absolute magnitude — CMD + \(M_G\) identity
3. Tighten poe — faint MS / distant giants thin
4. Parallax floor — 3D volume shrink
5. Latitude / colour-error — dust/noise, not a new population
6. Legend — axes, cuts, biases; inverse-parallax; RUWE ≠ mass ratio; no extinction cube claimed
7. Open questions — three cards with “I’m not sure” / “nobody is sure” labels from the script

## Deliverables

1. Scene files or equivalent renders for spoken order 1→7
2. Burned-in short On-Screen Subtitle (index) per beat; soft captions = Narration text
3. Assembled spoken cut (video + audio + soft Narration track), modeled on astro-manim `assemble-spoken`
4. A one-page render checklist mapping each script beat → scene file → timestamp

## Do not

- Download wholesale Gaia tables
- Edit gaia-data-science writeup PDF / chapters unless asked
- Change narration science claims without citing a gaia-data-science path
- Skip legend or open-question scenes

## First action

Read gaia-explore `narration/script.md` and implement Scene 1 only as a smoke render; then proceed 2→7 without reordering.
