# Upload pack — handoff to a video-generation agent

This repo curates an **upload pack**: docs + explorer-derived control/beat artifacts. Upload these to an **external** video-generation agent. Do **not** expect gaia-explore to produce `spoken.mp4`.

## Include

| Path | Role |
| --- | --- |
| [`../narration/plan.md`](../narration/plan.md) | Spoken scene order + dataset lever / math per scene |
| [`../narration/rubric.md`](../narration/rubric.md) | What each beat must show and say |
| [`../narration/script.md`](../narration/script.md) | Clock-shaped beats; Visual Action includes cut values, \(N\), camera/scale from Dash |
| [`../SCENE.md`](../SCENE.md) | Visual contract (anchor equation, colors, beat list) |
| [`gaia_multiscale_video.md`](gaia_multiscale_video.md) | Pedagogy / pack-authoring prompt (ISM multiscale arc) |
| [`video_gen.md`](video_gen.md) | Instructions for the **external** video agent consuming this pack |

### Curated data reference (not a blob)

Document for the agent (in the prompt or a short note alongside the upload):

```text
GAIA_DS_CACHE_ROOT=<host path or mirrored cache>
# POC sample:
$GAIA_DS_CACHE_ROOT/01-poc-hr-diagram/gaia_source_sample.parquet
```

Cite Sample Card \(N\) and quality filters from gaia-data-science Part I when the script uses them. Do **not** copy the parquet into the pack or re-fetch Gaia wholesale.

### Explorer-derived controls

Beats recorded from Dash (`uv run dash` → **Record beat**) land in `narration/script.md` with:

- Slider cut values (`poe`, parallax floor, \(|b|\`, colour error, …)
- \(N\) after cuts
- Scale / camera eye when captured

Those cut snapshots are the “visually interesting controls” the video agent should re-enact. Inspect with `uv run export-script --list`.

## Exclude

- `scenes/*.py` and any Manim project tree
- Local TTS / assemble outputs (`media/`, `uv run narrate`, `uv run assemble-spoken`)
- `src/gaia_explore/render.py` pipeline how-tos
- Wholesale Gaia downloads or course-reader PDF edits
- Secrets / machine-local paths beyond the documented cache pointer

## Suggested upload order

1. `plan/video_gen.md` (agent instructions)
2. `narration/script.md` (frozen spoken clock + recorded cuts)
3. `narration/plan.md`, `narration/rubric.md`
4. `SCENE.md`
5. `plan/gaia_multiscale_video.md`
6. Cache pointer + Sample Card facts (as text in the agent session)

## How the pack is built

1. Explore the POC sample in Dash; find controls that change CMD / XYZ for a clear pedagogical reason.
2. Record beats into `narration/script.md`.
3. Keep plan / rubric / SCENE / prompts aligned with those beats.
4. Upload the **Include** set to the external video agent; follow [`video_gen.md`](video_gen.md).
