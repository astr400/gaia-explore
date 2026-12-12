# Prompt — Gaia multi-scale video pack (ISM-illustration model)

Author a **detailed, structured prompt/script pack** for an educational video about Gaia DR4 sampling and the HR / colour–magnitude diagram, using the same pedagogical pattern as an ISM phases illustration (Astro 400/700 PS4 style): start with a wide overview, then **zoom panels at successive scales**, annotate **numbers / equations / timescales**, mark **extreme simplifications**, and end with **honest unknowns**.

The pack is uploaded to an **external** video-generation agent. This repo explores curated data and curates prompts; it does **not** generate the movie.

Do **not** invent a new pedagogy. Ground every scene in the public repos below. Prefer reading those trees over guessing.

This file is the agent prompt SSOT for the multiscale pack. Spoken ownership lives under [`../narration/`](../narration/); visual contract: [`../SCENE.md`](../SCENE.md); handoff list: [`upload_pack.md`](upload_pack.md).

## Public source repos (read)

1. **https://github.com/astr400/gaia-data-science**  
   Course reader + analyses. Dual mission: astrophysics fundamentals **and** honest selection / sampling.  
   Priority paths:
   - `writeup/` (especially Part I: `ch11_parent_sample.tex` … `ch14_clean_cmd.tex`; dust: `ch31_dust.tex` when present)
   - `STYLE.md`, `AGENTS.md`, `reports/course-concept-roadmap.md`
   - `analyses/02-01-interactive-cmd/` and `common/python/gaia_common/cmd.py`, `cmd_filters.py`
   - Absolute magnitude SSOT: \(M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10\)

2. **https://github.com/astr400/gaia-explore** (this repo)  
   Curated-data explorer + upload-pack curator (not a movie renderer).  
   Priority paths:
   - `narration/plan.md`, `narration/rubric.md`, `narration/script.md`
   - `plan/upload_pack.md`, `plan/video_gen.md`
   - `src/gaia_explore/app.py`, `filters.py`, `coords.py`, `beats.py`
   - Use the Dash explorer to find visually interesting controls; record them into `script.md`; use the seven multiscale beats as the spoken spine; extend only with evidence from gaia-data-science chapters.

3. **https://github.com/astr400/astro-manim**  
   **Video structure model** (spoken clock shape, not the polytrope physics itself).  
   Priority paths:
   - `narration/script.md` — Timestamp → On-Screen Subtitle → Visual Action → Narration
   - `narration/plan.md`, `narration/rubric.md`, `SCENE.md`
   - Pipeline idea: one Narration line per visual transform; checkable clock; deferred items named explicitly

## ISM structural model (structure only)

Pattern (overview → zooms → annotations → unknowns), as in PS4 “Phases of the Interstellar Medium” illustration prompts:

- Overview of the system
- Zoom panels at different scales
- Densities / compositions / temperatures / energy sources / timescales where appropriate → here: \(N\), cuts, \(M_G\), \(d_{\mathrm{pc}}\), selection biases
- Legend
- Note oversimplifications
- List questions labeled **“I’m not sure”** vs **“nobody is sure”**

No local `astro-psets` checkout is required; follow that pattern in this repo’s narration artifacts.

Optional physics language (read-only if available): https://github.com/astr400/astro-study — do not paste locked notes into the script.

## Deliverable shape (like astro-manim)

| Artifact | Owns |
| --- | --- |
| `narration/plan.md` | Spoken scene order + which figure / slider / math each scene follows |
| `narration/rubric.md` | What each scene **must show** and **must say** |
| `narration/script.md` | Per-beat: Timestamp, On-Screen Subtitle, Visual Action (incl. recorded cuts), Narration |
| `SCENE.md` | Visual contract: corner anchor equation, color meanings, beat list |
| `plan/upload_pack.md` | What to upload to the external video agent |
| `plan/video_gen.md` | Instructions for that external agent |
| This file | Pack-authoring / multiscale pedagogy SSOT |

Rules:
- One idea per beat; one Narration sentence per Visual Action transform.
- No TAP/ops jargon in narration (no “ADQL”, “TOP”, job status).
- Selection honesty: representative `random_index` draw ≠ complete luminosity function; state Malmquist / volume / S/N bias when cuts change the CMD.
- Never download wholesale Gaia tables; cite the cached POC / stated sample only.
- Movie render happens **outside** this repo via the upload pack; the **script must be clock-ready**.

## Multi-scale video arc

**Panel 1 — Galaxy overview (wide)**  
All-sky / Galactic footprint of the parent sample; state \(N\) and that residual structure is sampling error under a stated draw.

**Panel 2 — Distance scale**  
Parallax → \(d_{\mathrm{pc}} = 1000/\varpi_{\mathrm{mas}}\) and absolute magnitude identity. CMD with \(M_G\) bright-up.

**Panel 3 — Quality / S/N zoom**  
Tighten \(\varpi/\sigma_\varpi\); annotate how the faint MS and distant giants thin (selection, not new physics).

**Panel 4 — Volume zoom**  
Parallax floor (e.g. \(\varpi > 10\) mas ⇒ \(d < 100\) pc); 3D XYZ cloud contracts.

**Panel 5 — Dust / photometry zoom**  
\(|b|\) and colour-error cuts; plane vs high-latitude contrast — dimming/reddening as ISM imprint on the CMD, without claiming a 3D dust cube.

**Panel 6 — Legend + simplifications**  
Axes, cuts, \(N\), colour meanings; label extreme simplifications (inverse-parallax distances, no extinction correction unless the chapter does, RUWE ≠ mass ratio).

**Panel 7 — Open questions**  
Three questions labeled **“I’m not sure”** vs **“nobody is sure”**, grounded in gaia-data-science coda / deferred list.

## Quantitative annotations (required)

Every zoom panel must carry at least one hard number or equation from the repos, e.g.:
- \(M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10\)
- \(d_{\mathrm{pc}} = 1000/\varpi_{\mathrm{mas}}\)
- Parent \(N \approx 2.7\times 10^{5}\) after stated quality filters (or the exact Sample Card \(N\) from the chapter cited)
- Cut values from `cmd_filters` / interactive CMD (poe, RUWE, colour error, \(|b|\`)

## Success criteria

1. A stranger can follow overview → zooms → legend → unknowns without opening Jupyter.
2. Every narration claim is traceable to a path in gaia-data-science or gaia-explore.
3. Script format matches the astro-manim beat shape.
4. Oversimplifications and open questions are first-class scenes, not footnotes.
5. No wholesale Gaia download instructions; no course-reader PDF edits unless explicitly requested.
6. Upload pack per `upload_pack.md` is enough for an external video agent (no in-repo render required).

## First action for agents

Read `narration/{plan,rubric,script}.md`, `SCENE.md`, and `plan/upload_pack.md`, then gaia-data-science Part I chapters + dust notes, before rewriting prose.
