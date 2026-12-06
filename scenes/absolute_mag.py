from manimlib import DOWN, FadeIn, Scene, Text, UP

from gaia_explore.stage import CALC, PHOTOMETRY, TARGET, corner_anchor, equation
from gaia_explore.timing import SceneClock


class AbsoluteMag(Scene):
    """Scene 2: distance modulus to M_G."""

    def construct(self):
        clock = SceneClock(self, "absolute-mag")
        self.add(corner_anchor())

        clock.begin_beat("s2.01")
        label = Text("CMD: M_G (bright up) vs BP-RP", font_size=26)
        label.to_edge(UP)
        line = equation(TARGET, font_size=36)
        line.set_color(PHOTOMETRY)
        line.next_to(label, DOWN, buff=0.7)
        hint = Text("parallax turns G into absolute magnitude", font_size=22)
        hint.set_color(CALC)
        hint.next_to(line, DOWN, buff=0.45)
        clock.play(FadeIn(label), FadeIn(line), FadeIn(hint))
        clock.hold_beat()
        clock.finish_clip()
