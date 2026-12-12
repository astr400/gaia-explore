# Pack — Gaia multiscale (ISM-style)

**Upload this entire directory** to an external video-generation agent. Do **not** expect gaia-explore to produce `spoken.mp4`.

## Contents

| File | Role |
| --- | --- |
| [`video_gen.md`](video_gen.md) | Instructions for the **external** video agent |
| [`pedagogy.md`](pedagogy.md) | Pack-authoring / ISM multiscale pedagogy SSOT |
| [`SCENE.md`](SCENE.md) | Visual contract (anchor equation, colors, beat list) |
| [`plan.md`](plan.md) | Spoken scene order + dataset lever / math per scene |
| [`rubric.md`](rubric.md) | What each beat must show and say |
| [`script.md`](script.md) | Clock-shaped beats; Visual Action includes cut values, \(N\), camera/scale |
| [`controls.jsonl`](controls.jsonl) | Machine-readable cut snapshots (created/updated by Dash **Record beat**) |

### Curated data reference (not a blob)

```text
GAIA_DS_CACHE_ROOT=<host path or mirrored cache>
# POC sample:
$GAIA_DS_CACHE_ROOT/01-poc-hr-diagram/gaia_source_sample.parquet
```

Cite Sample Card \(N\) and quality filters from gaia-data-science Part I when the script uses them. Do **not** copy the parquet into the pack or re-fetch Gaia wholesale.

## Explorer-derived controls

Beats from Dash (`uv run dash` → **Record beat**) append to `script.md` and `controls.jsonl` in this directory (active pack via `GAIA_EXPLORE_PACK`, default `gaia_multiscale`).

Inspect:

```bash
uv run export-script --list
uv run export-script --last
```

## Exclude from upload

- Sibling `scenes/*.py` / Manim / TTS / assemble outputs
- Wholesale Gaia downloads or course-reader PDF edits
- Secrets beyond the documented cache pointer

## Suggested read order (for the video agent)

1. `video_gen.md`
2. `script.md`
3. `controls.jsonl` (if present)
4. `plan.md`, `rubric.md`
5. `SCENE.md`
6. `pedagogy.md`
7. Cache pointer + Sample Card facts (session note)

## How this pack is built

1. Explore the POC sample in Dash; find controls that change CMD / XYZ for a clear pedagogical reason.
2. Record beats into this pack’s `script.md` + `controls.jsonl`.
3. Keep plan / rubric / SCENE / prompts aligned with those beats.
4. Upload **this directory** to the external video agent.
