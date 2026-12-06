"""Layout helpers. Colors and beats are owned by SCENE.md."""

from manimlib import BLUE, RED, Tex, UR, WHITE, YELLOW

GEOMETRY = YELLOW
PHOTOMETRY = RED
SELECTION = BLUE
CALC = WHITE

TARGET = R"M_G=G+5\log_{10}(\varpi_{\mathrm{mas}})-10"
RUN = 0.75


def equation(tex: str, font_size: int = 30):
    return Tex(tex, font_size=font_size)


def corner_anchor():
    mob = equation(TARGET, font_size=20)
    mob.set_opacity(0.5)
    mob.to_corner(UR)
    return mob
