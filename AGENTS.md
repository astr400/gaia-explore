# Agent notes

Human setup: [`README.md`](README.md). Packs: [`packs/README.md`](packs/README.md). Default video prompt: [`packs/gaia_multiscale/`](packs/gaia_multiscale/). Do not add always-on `.cursor/rules`.

This repository is **gaia-explore**: a **sidecar** with two jobs — explore a curated Gaia sample, and curate **one directory per video prompt** under `packs/` for an external video-generation agent. It is not the course reader and it does **not** own movie generation.

## Product

- Audience: analysts discovering visually interesting selection controls on a Gaia DR4 POC sample, then packaging spoken beats + prompts for a video agent elsewhere.
- Live surface: Plotly Dash (`uv run dash`) — CMD density, Galactic XYZ, selection sliders, beat recorder.
- Pack product: `packs/<prompt_id>/` — self-contained upload (spoken spine, SCENE, pedagogy, video_gen, controls); cache pointer, not parquet blobs.
- Default pack: [`packs/gaia_multiscale/`](packs/gaia_multiscale/) (`GAIA_EXPLORE_PACK`, default `gaia_multiscale`).
- Pedagogy: ISM-style multiscale overview → zooms → legend → unknowns ([`packs/gaia_multiscale/pedagogy.md`](packs/gaia_multiscale/pedagogy.md)).

## Environment

- One virtualenv: `uv sync` from this repo root (Python ≥ 3.12). Never `sudo`, `apt`, or Conda for project Python.
- Run with `uv run dash`, `uv run export-script`.
- Bulk sample: sibling gaia-data-science cache (`GAIA_DS_CACHE_ROOT`, default path documented in README). Read-only.
- Active pack: `GAIA_EXPLORE_PACK` → `packs/<id>/` ([`src/gaia_explore/pack.py`](src/gaia_explore/pack.py)).

## Source of truth

| Layer | Path | Owns | Must not own |
| --- | --- | --- | --- |
| This file | `AGENTS.md` | Map, env, locks | Pedagogy essays |
| Human setup | `README.md` | Install, cache, CLI | Course chapters |
| Packs index | `packs/README.md` | List of video-prompt dirs | Cut code |
| Multiscale pack | `packs/gaia_multiscale/` | Full upload for that prompt | Movie files; parquet blobs |
| Pack manifest | `packs/<id>/README.md` | What to upload | Render CLIs |
| Pedagogy | `packs/<id>/pedagogy.md` | Pack-authoring / ISM pedagogy | Cut code; in-repo Manim |
| Video gen | `packs/<id>/video_gen.md` | Instructions for an **external** video agent | Pedagogy rewrite; local assemble |
| Visual contract | `packs/<id>/SCENE.md` | Anchor equation, colors, beat list | Narration prose |
| Spoken order | `packs/<id>/plan.md` | Beat list | Cut semantics |
| Completeness | `packs/<id>/rubric.md` | What each beat must show | TAP recipes |
| Spoken clock | `packs/<id>/script.md` | Timestamps, visual action, narration, recorded cuts | Movie files |
| Control snapshots | `packs/<id>/controls.jsonl` | Machine-readable cut / N / camera rows | Pedagogy prose |
| Pack paths | `src/gaia_explore/pack.py` | Active pack resolution | UI |
| App | `src/gaia_explore/app.py` | Dash UI | Writeup PDF |
| Filters | `src/gaia_explore/filters.py` | Slider → cut wrap | New selection physics |
| Coords / math | `src/gaia_explore/coords.py` | \(M_G\), Galactic XYZ | Plot essays |
| Beats | `src/gaia_explore/beats.py` | Append / export into active pack | TTS |
| Clock | `src/gaia_explore/clock.py` | Beat IDs / times / SRT (archival) | Pedagogy |
| Render | `src/gaia_explore/render.py` | Archival preview / assemble (out of product) | Dash UI |
| Scenes | `scenes/*.py` | Archival Manim picture beats | Science claims; product surface |
| Data | `src/gaia_explore/data.py` | Load POC parquet | Wholesale Gaia fetch |

## Locks

- Do **not** edit sibling `gaia-data-science/writeup/` or gather figures into the course reader from this tree.
- Do **not** modify `astro-manim` or `astro-study` unless the human asks.
- Cut semantics mirror `gaia_common.cmd_filters` — do not invent mass/radius sliders.
- Do **not** treat in-repo Manim/TTS/assemble as the path to a viewer cut; movies are produced by an external agent from a pack directory.
- Keep **all** files for a given video prompt inside one `packs/<id>/` directory.

## Explorer → pack workflow

1. `uv run dash` on the curated POC sample.
2. Find visually interesting controls (CMD + XYZ change for a clear pedagogical reason).
3. Record beat / export into the active pack (`uv run export-script --list`).
4. Upload the whole `packs/<id>/` directory to the external video agent.

## Archival (out of product scope)

Local `check-clock` / `preview` / `narrate` / `assemble-spoken` and [`scenes/`](scenes/) may remain on disk. Do not document them as the product path. Scene map (archival): [`scenes/plan.md`](scenes/plan.md).
