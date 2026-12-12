# gaia-explore

Two products in one sidecar to [gaia-data-science](https://github.com/astr400/gaia-data-science):

1. **Data explorer** — slider-driven Gaia colour–magnitude + Galactic 3D view of the curated POC sample. Use it to find **visually interesting controls**.
2. **Video-prompt packs** — one directory per video prompt under [`packs/`](packs/), uploaded whole to an **external** video-generation agent. This repo does **not** generate movies.

Beat shape follows [astro-manim](https://github.com/astr400/astro-manim). Agent map: [`AGENTS.md`](AGENTS.md). Packs index: [`packs/README.md`](packs/README.md).

## Setup

```bash
cd /home/plastic/src/gaia-explore
uv sync
```

Needs the POC sample from gaia-data-science:

```bash
export GAIA_DS_CACHE_ROOT=/mnt/fast_drive/uCloud/ml_cache/gaia-data-science
# expects $GAIA_DS_CACHE_ROOT/01-poc-hr-diagram/gaia_source_sample.parquet
```

Optional active pack (default `gaia_multiscale`):

```bash
export GAIA_EXPLORE_PACK=gaia_multiscale
```

## Explore (find interesting controls)

```bash
uv run dash
# opens http://127.0.0.1:8050
```

Move selection sliders (or apply a multiscale preset); CMD and 3D update together. When a cut looks pedagogically useful, **Record beat** appends to the active pack’s `script.md` and `controls.jsonl` (e.g. [`packs/gaia_multiscale/`](packs/gaia_multiscale/)).

```bash
uv run export-script --list   # scene titles in active pack
uv run export-script --last   # latest controls.jsonl row + script block
```

## Upload a video-prompt pack

Upload the **entire pack directory** (e.g. [`packs/gaia_multiscale/`](packs/gaia_multiscale/)) to the external agent. Manifest: that directory’s `README.md`. Start the agent on `video_gen.md`.

## Out of scope

- In-repo movie render (Manim / TTS / assemble) — archival code may exist; not the product surface
- Course-reader PDF (`gaia-data-science/writeup/`)
- Wholesale Gaia downloads
