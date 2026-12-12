# gaia-explore

Two products in one sidecar to [gaia-data-science](https://github.com/astr400/gaia-data-science):

1. **Data explorer** — slider-driven Gaia colour–magnitude + Galactic 3D view of the curated POC sample. Use it to find **visually interesting controls**.
2. **Video-agent upload pack** — curated docs + explorer-derived beat/control snapshots for an **external** video-generation agent. This repo does **not** generate movies.

Beat shape follows [astro-manim](https://github.com/astr400/astro-manim). Agent map: [`AGENTS.md`](AGENTS.md). Pack checklist: [`plan/upload_pack.md`](plan/upload_pack.md).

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

## Explore (find interesting controls)

```bash
uv run dash
# opens http://127.0.0.1:8050
```

Move selection sliders; CMD and 3D update together. When a cut looks pedagogically useful, **Record beat** appends a block (including cut values and \(N\)) to [`narration/script.md`](narration/script.md).

```bash
uv run export-script --list   # print recorded beat count / last block
```

## Upload pack for a video agent

Hand the external agent the files listed in [`plan/upload_pack.md`](plan/upload_pack.md): spoken spine, visual contract, pedagogy prompt, video-agent instructions, and explorer-recorded beats (control snapshots). Point at the POC cache path; do not upload wholesale Gaia tables.

- Pedagogy / pack authoring prompt: [`plan/gaia_multiscale_video.md`](plan/gaia_multiscale_video.md)
- Instructions for the **external** video agent: [`plan/video_gen.md`](plan/video_gen.md)
- Visual contract: [`SCENE.md`](SCENE.md)
- Spoken order: [`narration/plan.md`](narration/plan.md)
- Draft clock: [`narration/script.md`](narration/script.md)

## Out of scope

- In-repo movie render (Manim / TTS / assemble) — archival code may exist; not the product surface
- Course-reader PDF (`gaia-data-science/writeup/`)
- Wholesale Gaia downloads
