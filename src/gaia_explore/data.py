"""Load the gaia-data-science POC parent sample (read-only cache)."""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

import pandas as pd

from gaia_explore.coords import ensure_absolute_g, galactic_xyz_pc

CACHE_ENV = "GAIA_DS_CACHE_ROOT"
DEFAULT_CACHE = Path("/mnt/fast_drive/uCloud/ml_cache/gaia-data-science")
POC_ID = "01-poc-hr-diagram"
SAMPLE_NAME = "gaia_source_sample.parquet"


def cache_root() -> Path:
    override = os.environ.get(CACHE_ENV)
    if override:
        return Path(override).expanduser().resolve()
    return DEFAULT_CACHE


def poc_parquet_path() -> Path:
    return cache_root() / POC_ID / SAMPLE_NAME


@lru_cache(maxsize=1)
def load_parent() -> pd.DataFrame:
    path = poc_parquet_path()
    if not path.is_file():
        raise FileNotFoundError(
            f"Missing POC sample at {path}. "
            f"Set {CACHE_ENV} to the gaia-data-science cache root."
        )
    frame = pd.read_parquet(path)
    frame = ensure_absolute_g(frame)
    return galactic_xyz_pc(frame)
