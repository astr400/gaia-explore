"""Active video-prompt pack directory (one dir per prompt)."""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKS_ROOT = ROOT / "packs"
DEFAULT_PACK_ID = "gaia_multiscale"
PACK_ENV = "GAIA_EXPLORE_PACK"


def active_pack_id() -> str:
    return os.environ.get(PACK_ENV, DEFAULT_PACK_ID).strip() or DEFAULT_PACK_ID


def pack_dir(pack_id: str | None = None) -> Path:
    """Return ``packs/<id>/`` for the active (or named) video prompt."""
    return PACKS_ROOT / (pack_id or active_pack_id())


def script_path(pack_id: str | None = None) -> Path:
    return pack_dir(pack_id) / "script.md"


def controls_path(pack_id: str | None = None) -> Path:
    return pack_dir(pack_id) / "controls.jsonl"
