from manimlib import DOWN, FadeIn, Scene, Text, UP

from gaia_explore.stage import SELECTION, corner_anchor, equation
from gaia_explore.timing import SceneClock


class DustColour(Scene):
    """Scene 5: latitude and colour-error cuts."""

    def construct(self):
        clock = SceneClock(self, "dust")
        self.add(corner_anchor())

        clock.begin_beat("s5.01")
        title = Text("Dust and photometric noise", font_size=30)
        title.to_edge(UP)
        cuts = equation(R"|b|\ \mathrm{min},\quad \sigma_{\mathrm{BP-RP}}\ \mathrm{max}", font_size=30)
        cuts.set_color(SELECTION)
        cuts.next_to(title, DOWN, buff=0.5)
        note = Text("quiets red/faint end — not a new stellar class", font_size=22)
        note.next_to(cuts, DOWN, buff=0.4)
        clock.play(FadeIn(title), FadeIn(cuts), FadeIn(note))
        clock.hold_beat()
        clock.finish_clip()
