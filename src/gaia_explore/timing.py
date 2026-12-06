"""SceneClock: sync waits to narration beats; burn in short index captions."""

from __future__ import annotations

from manimlib import DOWN, FadeIn, FadeOut, Text, TransformMatchingTex, VGroup

from gaia_explore.clock import BEATS, CUES, Beat, beats_for_clip, clock_enabled
from gaia_explore.stage import RUN, equation

FAST_HOLD = 0.25
INDEX_SIZE = 20
SUB_IN = 0.25
SUB_OUT = 0.2


class SceneClock:
    def __init__(self, scene, clip: str):
        self.scene = scene
        self.clip = clip
        self.enabled = clock_enabled()
        self.elapsed = 0.0
        self._captions = None
        self._beat: Beat | None = None
        self.cues = CUES.get(clip, {})

    def begin_beat(self, beat_id: str) -> None:
        beat = BEATS[beat_id]
        if beat.clip != self.clip:
            raise ValueError(f"{beat_id} belongs to {beat.clip}, not {self.clip}")
        if self._captions is not None and self.enabled:
            self._clear_captions()
        self._beat = beat
        if self.enabled:
            self.sync(beat.local_start)
            self._show_index(beat.subtitle)

    def play(self, *anims, run_time: float = RUN):
        self.scene.play(*anims, run_time=run_time)
        self.elapsed += run_time

    def wait(self, dt: float) -> None:
        if dt <= 0:
            return
        self.scene.wait(dt)
        self.elapsed += dt

    def sync(self, t_local: float) -> None:
        if not self.enabled:
            return
        gap = t_local - self.elapsed
        if gap > 1e-6:
            self.wait(gap)

    def hold_beat(self) -> None:
        beat = self._beat
        if beat is None:
            raise RuntimeError("hold_beat with no active beat")
        if self.enabled:
            self.sync(beat.local_end)
        else:
            self.wait(FAST_HOLD)
        self._beat = None

    def finish_clip(self) -> None:
        if self.enabled:
            owned = beats_for_clip(self.clip)
            end = max(b.local_end for b in owned)
            self.sync(end)
        if self._captions is not None:
            self._clear_captions()

    def replace(self, old, new_tex: str, font_size: int = 30):
        new = equation(new_tex, font_size=font_size)
        new.move_to(old)
        self.play(TransformMatchingTex(old, new))
        return new

    def _show_index(self, subtitle: str) -> None:
        index_mob = Text(subtitle, font_size=INDEX_SIZE)
        index_mob.to_edge(DOWN, buff=0.35)
        self._captions = VGroup(index_mob)
        self.scene.play(FadeIn(self._captions), run_time=SUB_IN)
        self.elapsed += SUB_IN

    def _clear_captions(self) -> None:
        if self._captions is None:
            return
        self.scene.play(FadeOut(self._captions), run_time=SUB_OUT)
        self.elapsed += SUB_OUT
        self._captions = None
