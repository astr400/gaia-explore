"""Multiscale SliderState presets for the Dash explorer (script / plan spines)."""

from __future__ import annotations

from gaia_explore.filters import SliderState

# Baseline matches SliderState defaults and script Scene 1 quality floor.
BASELINE = SliderState()

PRESETS: dict[str, SliderState] = {
    "baseline": BASELINE,
    "tighten_poe": SliderState(parallax_over_error_min=30.0),
    "parallax_floor": SliderState(parallax_min_mas=10.0),  # d < 100 pc
    "latitude_colour": SliderState(abs_b_min_deg=20.0, colour_error_max=0.03),
    "colour_window": SliderState(bp_rp_min=0.5, bp_rp_max=2.0),
}

PRESET_LABELS: dict[str, str] = {
    "baseline": "1 · Parent / baseline",
    "tighten_poe": "3 · Tighten poe (≥30)",
    "parallax_floor": "4 · Parallax floor (ϖ≥10 mas)",
    "latitude_colour": "5 · |b| + colour-error",
    "colour_window": "Colour window (0.5–2)",
}


def preset_options() -> list[dict[str, str]]:
    return [{"label": PRESET_LABELS[k], "value": k} for k in PRESETS]


def get_preset(key: str) -> SliderState:
    return PRESETS.get(key, BASELINE)
