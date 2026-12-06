# gaia-explore

Slider-driven Gaia colour–magnitude + Galactic 3D explorer that **authors video-script beats**. Sibling to [gaia-data-science](https://github.com/astr400/gaia-data-science); narration shape follows [astro-manim](https://github.com/astr400/astro-manim). Agent map: [`AGENTS.md`](AGENTS.md).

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

## Run

```bash
uv run dash
# opens http://127.0.0.1:8050
```

Move selection sliders; CMD and 3D update together. **Record beat** appends a block to [`narration/script.md`](narration/script.md).

```bash
uv run export-script --list   # print recorded beat count / last block
```

## Multiscale video (ISM-style)

Agent prompt (overview → zoom panels → legend → unknowns): [`plan/gaia_multiscale_video.md`](plan/gaia_multiscale_video.md).

Video generation prompt (render / assemble): [`plan/video_gen.md`](plan/video_gen.md).

Visual contract: [`SCENE.md`](SCENE.md). Spoken order: [`narration/plan.md`](narration/plan.md). Draft clock: [`narration/script.md`](narration/script.md) (seven scenes).

## Render video

```bash
uv run check-clock
uv run preview parent          # Scene 1 smoke
uv run preview all
uv run narrate && uv run assemble-spoken
# → media/narration/spoken.mp4
```

Checklist: [`scenes/plan.md`](scenes/plan.md). Gen prompt: [`plan/video_gen.md`](plan/video_gen.md).

## Out of scope

Course-reader PDF (`gaia-data-science/writeup/`), wholesale Gaia downloads.
