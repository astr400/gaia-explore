from manimlib import DOWN, FadeIn, Scene, Text, UP

from gaia_explore.stage import SELECTION, corner_anchor, equation
from gaia_explore.timing import SceneClock


class PoeTighten(Scene):
    """Scene 3: tighten parallax S/N."""

    def construct(self):
        clock = SceneClock(self, "poe")
        self.add(corner_anchor())

        clock.begin_beat("s3.01")
        title = Text("Tighten parallax S/N", font_size=32)
        title.to_edge(UP)
        cut = equation(R"\varpi/\sigma_{\varpi}:\ 10\rightarrow 30", font_size=34)
        cut.set_color(SELECTION)
        cut.next_to(title, DOWN, buff=0.55)
        effect = Text("faint MS and distant giants thin; N falls", font_size=24)
        effect.next_to(cut, DOWN, buff=0.4)
        clock.play(FadeIn(title), FadeIn(cut), FadeIn(effect))
        clock.hold_beat()
        clock.finish_clip()
