# Agent notes

Human setup: [`README.md`](README.md). Multiscale video prompt: [`plan/gaia_multiscale_video.md`](plan/gaia_multiscale_video.md). Visual contract: [`SCENE.md`](SCENE.md). Do not add always-on `.cursor/rules`.

This repository is **gaia-explore**: a **sidecar** for slider-driven Gaia exploration that authors a **video script**. It is not the course reader.

## Product

- Audience: analysts drafting spoken beats that walk selection + mathematics on a Gaia DR4 sample.
- Live surface: Plotly Dash (`uv run dash`) — CMD density, Galactic XYZ, selection sliders, beat recorder.
- Spoken product: [`narration/script.md`](narration/script.md) (astro-manim-shaped: timestamp, subtitle, visual action, narration).
- Pedagogy: ISM-style multiscale overview → zooms → legend → unknowns ([`plan/gaia_multiscale_video.md`](plan/gaia_multiscale_video.md)).

## Environment

- One virtualenv: `uv sync` from this repo root (Python ≥ 3.12). Never `sudo`, `apt`, or Conda for project Python.
- Run with `uv run dash`, `uv run export-script`.
- Bulk sample: sibling gaia-data-science cache (`GAIA_DS_CACHE_ROOT`, default path documented in README). Read-only.

## Source of truth

| Layer | Path | Owns | Must not own |
| --- | --- | --- | --- |
| This file | `AGENTS.md` | Map, env, locks | Pedagogy essays |
| Human setup | `README.md` | Install, cache, CLI | Course chapters |
| Multiscale prompt | `plan/gaia_multiscale_video.md` | Agent prompt; ISM panel pedagogy; public repo pointers | Cut code; Manim scenes |
| Video gen prompt | `plan/video_gen.md` | Render/assemble instructions from frozen script | Pedagogy rewrite; science claims |
| Visual contract | `SCENE.md` | Anchor equation, colors, beat list | Narration prose |
| Spoken order | `narration/plan.md` | Beat list | Cut semantics |
| Completeness | `narration/rubric.md` | What each beat must show | TAP recipes |
| Spoken clock | `narration/script.md` | Timestamps, visual action, narration | Manim scenes (deferred) |
| App | `src/gaia_explore/app.py` | Dash UI | Writeup PDF |
| Filters | `src/gaia_explore/filters.py` | Slider → cut wrap | New selection physics |
| Coords / math | `src/gaia_explore/coords.py` | \(M_G\), Galactic XYZ | Plot essays |
| Beats | `src/gaia_explore/beats.py` | Append / export script blocks | TTS |
| Clock | `src/gaia_explore/clock.py` | Beat IDs / times / SRT | Pedagogy |
| Render | `src/gaia_explore/render.py` | preview / assemble-spoken | Dash UI |
| Scenes | `scenes/*.py` | Manim picture beats | Science claims |
| Data | `src/gaia_explore/data.py` | Load POC parquet | Wholesale Gaia fetch |

## Locks

- Do **not** edit sibling `gaia-data-science/writeup/` or gather figures into the course reader from this tree.
- Do **not** modify `astro-manim` or `astro-study` unless the human asks.
- Cut semantics mirror `gaia_common.cmd_filters` — do not invent mass/radius sliders.

## Render pipeline

- `uv run check-clock` — script timestamps ↔ `gaia_explore.clock`
- `uv run preview [parent|all|spoken]` — low-quality manimgl; `--clock` for holds
- `uv run narrate` / `uv run assemble-spoken` — TTS + viewer cut
- Scene map: [`scenes/plan.md`](scenes/plan.md)
