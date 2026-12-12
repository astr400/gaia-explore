# Agent notes

Human setup: [`README.md`](README.md). Upload pack: [`plan/upload_pack.md`](plan/upload_pack.md). Multiscale prompt: [`plan/gaia_multiscale_video.md`](plan/gaia_multiscale_video.md). Visual contract: [`SCENE.md`](SCENE.md). Do not add always-on `.cursor/rules`.

This repository is **gaia-explore**: a **sidecar** with two jobs — explore a curated Gaia sample, and curate an **upload pack** (docs + control/beat artifacts) for an external video-generation agent. It is not the course reader and it does **not** own movie generation.

## Product

- Audience: analysts discovering visually interesting selection controls on a Gaia DR4 POC sample, then packaging spoken beats + prompts for a video agent elsewhere.
- Live surface: Plotly Dash (`uv run dash`) — CMD density, Galactic XYZ, selection sliders, beat recorder.
- Pack product: [`plan/upload_pack.md`](plan/upload_pack.md) — narration spine, SCENE contract, pedagogy + video-agent prompts, explorer-recorded cuts; cache pointer, not parquet blobs.
- Spoken spine: [`narration/script.md`](narration/script.md) (astro-manim-shaped: timestamp, subtitle, visual action, narration).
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
| Upload pack | `plan/upload_pack.md` | What to hand a video agent | Render CLIs; parquet copies |
| Multiscale prompt | `plan/gaia_multiscale_video.md` | Pack-authoring / ISM pedagogy; public repo pointers | Cut code; in-repo Manim |
| Video gen prompt | `plan/video_gen.md` | Instructions for an **external** video agent | Pedagogy rewrite; science claims; local assemble |
| Visual contract | `SCENE.md` | Anchor equation, colors, beat list | Narration prose |
| Spoken order | `narration/plan.md` | Beat list | Cut semantics |
| Completeness | `narration/rubric.md` | What each beat must show | TAP recipes |
| Spoken clock | `narration/script.md` | Timestamps, visual action, narration, recorded cuts | Movie files |
| App | `src/gaia_explore/app.py` | Dash UI | Writeup PDF |
| Filters | `src/gaia_explore/filters.py` | Slider → cut wrap | New selection physics |
| Coords / math | `src/gaia_explore/coords.py` | \(M_G\), Galactic XYZ | Plot essays |
| Beats | `src/gaia_explore/beats.py` | Append / export script blocks | TTS |
| Clock | `src/gaia_explore/clock.py` | Beat IDs / times / SRT (archival) | Pedagogy |
| Render | `src/gaia_explore/render.py` | Archival preview / assemble (out of product) | Dash UI |
| Scenes | `scenes/*.py` | Archival Manim picture beats | Science claims; product surface |
| Data | `src/gaia_explore/data.py` | Load POC parquet | Wholesale Gaia fetch |

## Locks

- Do **not** edit sibling `gaia-data-science/writeup/` or gather figures into the course reader from this tree.
- Do **not** modify `astro-manim` or `astro-study` unless the human asks.
- Cut semantics mirror `gaia_common.cmd_filters` — do not invent mass/radius sliders.
- Do **not** treat in-repo Manim/TTS/assemble as the path to a viewer cut; movies are produced by an external agent from the upload pack.

## Explorer → pack workflow

1. `uv run dash` on the curated POC sample.
2. Find visually interesting controls (CMD + XYZ change for a clear pedagogical reason).
3. Record beat / export control state into [`narration/script.md`](narration/script.md) (`uv run export-script --list`).
4. Hand the pack listed in [`plan/upload_pack.md`](plan/upload_pack.md) to the external video agent.

## Archival (out of product scope)

Local `check-clock` / `preview` / `narrate` / `assemble-spoken` and [`scenes/`](scenes/) may remain on disk. Do not document them as the product path. Scene map (archival): [`scenes/plan.md`](scenes/plan.md).
