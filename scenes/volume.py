from manimlib import DOWN, FadeIn, Scene, Text, UP

from gaia_explore.stage import GEOMETRY, corner_anchor, equation
from gaia_explore.timing import SceneClock


class VolumeFloor(Scene):
    """Scene 4: parallax floor / volume limit."""

    def construct(self):
        clock = SceneClock(self, "volume")
        self.add(corner_anchor())

        clock.begin_beat("s4.01")
        title = Text("Volume limit", font_size=32)
        title.to_edge(UP)
        dist = equation(R"d_{\mathrm{pc}}=1000/\varpi_{\mathrm{mas}}", font_size=34)
        dist.set_color(GEOMETRY)
        dist.next_to(title, DOWN, buff=0.5)
        floor = equation(R"\varpi>10\,\mathrm{mas}\Rightarrow d<100\,\mathrm{pc}", font_size=28)
        floor.set_color(GEOMETRY)
        floor.next_to(dist, DOWN, buff=0.4)
        note = Text("3D cloud contracts under the floor", font_size=22)
        note.next_to(floor, DOWN, buff=0.35)
        clock.play(FadeIn(title), FadeIn(dist), FadeIn(floor), FadeIn(note))
        clock.hold_beat()
        clock.finish_clip()
