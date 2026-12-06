"""Selection cuts — thin wrap of gaia_common.cmd_filters."""

from __future__ import annotations

from dataclasses import asdict, dataclass

import pandas as pd

from gaia_common.cmd_filters import apply_cmd_exploration_cuts


@dataclass(frozen=True)
class SliderState:
    parallax_over_error_min: float = 10.0
    ruwe_max: float = 1.4
    parallax_min_mas: float = 0.0
    g_mag_max: float = 21.0
    colour_error_max: float = 0.05
    abs_b_min_deg: float = 0.0
    bp_rp_min: float = -0.5
    bp_rp_max: float = 4.0

    def as_dict(self) -> dict:
        return asdict(self)


def apply_sliders(frame: pd.DataFrame, state: SliderState) -> pd.DataFrame:
    """Apply exploration cuts; RUWE max ≥ 5 disables the RUWE cut."""
    ruwe = None if state.ruwe_max >= 5.0 else state.ruwe_max
    return apply_cmd_exploration_cuts(
        frame,
        parallax_over_error_min=state.parallax_over_error_min,
        ruwe_max=ruwe,
        parallax_min_mas=state.parallax_min_mas,
        g_mag_max=state.g_mag_max,
        colour_error_max=state.colour_error_max,
        abs_b_min_deg=state.abs_b_min_deg,
        bp_rp_min=state.bp_rp_min,
        bp_rp_max=state.bp_rp_max,
    )


def gloss(state: SliderState) -> str:
    """One-line physics/selection gloss for the math strip."""
    bits: list[str] = []
    if state.parallax_over_error_min > 10:
        bits.append(f"poe≥{state.parallax_over_error_min:.0f} thins faint/distant")
    if state.parallax_min_mas > 0:
        d = 1000.0 / state.parallax_min_mas
        bits.append(f"ϖ≥{state.parallax_min_mas:.1f} mas → d<{d:.0f} pc")
    if state.ruwe_max < 5:
        bits.append(f"RUWE≤{state.ruwe_max:.2f}")
    if state.abs_b_min_deg > 0:
        bits.append(f"|b|≥{state.abs_b_min_deg:.0f}°")
    if state.colour_error_max < 0.05:
        bits.append(f"σ_BP-RP≤{state.colour_error_max:.3f}")
    return "; ".join(bits) if bits else "baseline-like cuts (representative field draw + quality floor)"
