from manimlib import DOWN, FadeIn, LEFT, Scene, Text, UP, VGroup

from gaia_explore.stage import PHOTOMETRY, SELECTION, corner_anchor
from gaia_explore.timing import SceneClock


class Legend(Scene):
    """Scene 6: legend and simplifications."""

    def construct(self):
        clock = SceneClock(self, "legend")
        self.add(corner_anchor())

        clock.begin_beat("s6.01")
        title = Text("Legend", font_size=32)
        title.to_edge(UP)
        a = Text("Axes: M_G (bright up) vs BP-RP; Galactic XYZ", font_size=22)
        a.set_color(PHOTOMETRY)
        b = Text("Cuts: poe, RUWE, varpi floor, |b|, colour-error", font_size=22)
        b.set_color(SELECTION)
        c = Text("N after stated quality filters", font_size=22)
        d = Text("Simplifications: inverse-parallax; no extinction map;", font_size=22)
        e = Text("RUWE is not a mass ratio", font_size=22)
        lines = VGroup(a, b, c, d, e)
        lines.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        lines.next_to(title, DOWN, buff=0.45)
        clock.play(FadeIn(title), FadeIn(lines))
        clock.hold_beat()
        clock.finish_clip()
