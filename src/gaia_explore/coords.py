"""Absolute magnitude and Galactic Cartesian coordinates."""

from __future__ import annotations

import numpy as np
import pandas as pd

from gaia_common.cmd import add_absolute_g_mag, absolute_g_magnitude

MG_TEX = r"$M_G = G + 5\log_{10}(\varpi_{\mathrm{mas}}) - 10$"
MG_PLAIN = "M_G = G + 5 log10(varpi_mas) - 10"


def ensure_absolute_g(frame: pd.DataFrame) -> pd.DataFrame:
    if "absolute_g_mag" in frame.columns:
        return frame
    return add_absolute_g_mag(frame)


def galactic_xyz_pc(frame: pd.DataFrame) -> pd.DataFrame:
    """Add ``x_pc``, ``y_pc``, ``z_pc`` from Galactic (l, b) and parallax.

    Right-handed Galactic: x toward the Galactic centre, z toward NGP.
    Distance d_pc = 1000 / parallax_mas.
    """
    out = frame.copy()
    parallax = pd.to_numeric(out["parallax"], errors="coerce").to_numpy(dtype=float)
    lon = np.deg2rad(pd.to_numeric(out["l"], errors="coerce").to_numpy(dtype=float))
    lat = np.deg2rad(pd.to_numeric(out["b"], errors="coerce").to_numpy(dtype=float))
    d = np.full_like(parallax, np.nan)
    ok = np.isfinite(parallax) & (parallax > 0) & np.isfinite(lon) & np.isfinite(lat)
    d[ok] = 1000.0 / parallax[ok]
    cos_b = np.cos(lat)
    out["x_pc"] = d * cos_b * np.cos(lon)
    out["y_pc"] = d * cos_b * np.sin(lon)
    out["z_pc"] = d * np.sin(lat)
    out["d_pc"] = d
    return out


def subsample(frame: pd.DataFrame, n_max: int, *, seed: int = 0) -> pd.DataFrame:
    if len(frame) <= n_max:
        return frame
    return frame.sample(n=n_max, random_state=seed)
