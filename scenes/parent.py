from manimlib import DOWN, FadeIn, Scene, Text, UP, VGroup

from gaia_explore.stage import SELECTION, corner_anchor, equation
from gaia_explore.timing import SceneClock


class ParentFootprint(Scene):
    """Scene 1: representative parent sample overview."""

    def construct(self):
        clock = SceneClock(self, "parent")
        self.add(corner_anchor())

        clock.begin_beat("s1.01")
        title = Text("Parent sample", font_size=36)
        title.to_edge(UP)
        n_line = equation(R"N\sim 2.7\times 10^{5}", font_size=34)
        n_line.set_color(SELECTION)
        n_line.next_to(title, DOWN, buff=0.45)
        note = Text("representative draw + quality cuts", font_size=24)
        note.next_to(n_line, DOWN, buff=0.35)
        cuts = Text("poe >= 10, RUWE <= 1.4, colour-error <= 0.05", font_size=20)
        cuts.set_color(SELECTION)
        cuts.next_to(note, DOWN, buff=0.3)
        group = VGroup(title, n_line, note, cuts)
        clock.play(FadeIn(group))
        clock.hold_beat()
        clock.finish_clip()
