# Scenes — render checklist

Spoken order matches [`../narration/script.md`](../narration/script.md). Prompt: [`../plan/video_gen.md`](../plan/video_gen.md).

| Beat | Clip | Scene file | Class | Timestamp |
| --- | --- | --- | --- | --- |
| s1.01 | parent | `parent.py` | `ParentFootprint` | 00:00–00:50 |
| s2.01 | absolute-mag | `absolute_mag.py` | `AbsoluteMag` | 00:50–01:40 |
| s3.01 | poe | `poe.py` | `PoeTighten` | 01:40–02:30 |
| s4.01 | volume | `volume.py` | `VolumeFloor` | 02:30–03:20 |
| s5.01 | dust | `dust.py` | `DustColour` | 03:20–04:10 |
| s6.01 | legend | `legend.py` | `Legend` | 04:10–05:10 |
| s7.01–03 | questions | `questions.py` | `OpenQuestions` | 05:10–06:30 |

```bash
uv run check-clock
uv run preview parent          # Scene 1 smoke
uv run preview all
uv run preview --clock spoken  # clocked holds
uv run narrate
uv run assemble-spoken         # → media/narration/spoken.mp4
```
