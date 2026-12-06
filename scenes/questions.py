from manimlib import DOWN, FadeIn, FadeOut, Scene, Text, UP

from gaia_explore.stage import SELECTION, corner_anchor
from gaia_explore.timing import SceneClock


class OpenQuestions(Scene):
    """Scene 7: open questions cards."""

    def construct(self):
        clock = SceneClock(self, "questions")
        self.add(corner_anchor())

        def card(title: str, body: str):
            t = Text(title, font_size=28)
            t.to_edge(UP)
            t.set_color(SELECTION)
            b = Text(body, font_size=22)
            b.next_to(t, DOWN, buff=0.55)
            return t, b

        clock.begin_beat("s7.01")
        t, b = card(
            "I'm not sure: extinction per star",
            "When does A_G change ridges more than latitude cuts?",
        )
        clock.play(FadeIn(t), FadeIn(b))
        clock.hold_beat()
        clock.play(FadeOut(t), FadeOut(b))

        clock.begin_beat("s7.02")
        t, b = card(
            "Nobody is sure: 3D dust",
            "Full external dust cubes need a new selection story.",
        )
        clock.play(FadeIn(t), FadeIn(b))
        clock.hold_beat()
        clock.play(FadeOut(t), FadeOut(b))

        clock.begin_beat("s7.03")
        t, b = card(
            "I'm not sure: XP / time domain",
            "Would XP spectra and epoch LCs re-rank these CMD features?",
        )
        clock.play(FadeIn(t), FadeIn(b))
        clock.hold_beat()
        clock.finish_clip()
