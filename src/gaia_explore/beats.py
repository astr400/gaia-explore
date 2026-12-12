"""Append exploration snapshots to narration/script.md (astro-manim shape)."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from gaia_explore.filters import SliderState, gloss

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "narration" / "script.md"


@dataclass(frozen=True)
class BeatSnapshot:
    title: str
    narration: str
    n_stars: int
    state: SliderState
    scale: float
    camera_eye: dict | None = None


def _next_scene_index(text: str) -> int:
    found = [int(m.group(1)) for m in re.finditer(r"^## Scene (\d+):", text, re.M)]
    return (max(found) + 1) if found else 1


def format_block(snap: BeatSnapshot, *, scene_index: int, clock_start: str = "TBD") -> str:
    eye = snap.camera_eye or {}
    eye_s = (
        f"eye=({eye.get('x', 1.25):.2f}, {eye.get('y', 1.25):.2f}, {eye.get('z', 1.25):.2f})"
        if eye
        else "eye=default"
    )
    cuts = ", ".join(f"{k}={v}" for k, v in snap.state.as_dict().items())
    return f"""## Scene {scene_index}: {snap.title}
**Scene Duration:** {clock_start} (placeholder until external video clock)

### Subtitle 01
* **Timestamp:** `{clock_start}`
* **On-Screen Subtitle:** "{snap.title}"
* **Visual Action (Dash / external video agent):**
  * CMD density + Galactic XYZ at scale={snap.scale:.2f}, {eye_s}.
  * Cuts: `{cuts}`.
  * N = {snap.n_stars:,}. Gloss: {gloss(snap.state)}.
* **Narration:** "{snap.narration}"
* **Recorded:** {datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")}

"""


def append_beat(snap: BeatSnapshot) -> Path:
    SCRIPT.parent.mkdir(parents=True, exist_ok=True)
    existing = SCRIPT.read_text(encoding="utf-8") if SCRIPT.is_file() else ""
    if not existing.strip():
        existing = (
            "# Gaia explore — spoken clock (draft)\n\n"
            "Beats recorded from the Dash explorer (visually interesting controls). "
            "Timestamps are placeholders until an external video agent locks a clock. "
            "Shape mirrors astro-manim `narration/script.md`. "
            "Upload pack: `plan/upload_pack.md`.\n\n"
        )
    idx = _next_scene_index(existing)
    block = format_block(snap, scene_index=idx)
    SCRIPT.write_text(existing.rstrip() + "\n\n" + block, encoding="utf-8")
    return SCRIPT


def list_scenes() -> list[str]:
    if not SCRIPT.is_file():
        return []
    return re.findall(r"^## Scene \d+: (.+)$", SCRIPT.read_text(encoding="utf-8"), re.M)


def export_cli() -> None:
    parser = argparse.ArgumentParser(
        description="Inspect recorded beats for the video-agent upload pack"
    )
    parser.add_argument("--list", action="store_true", help="List scene titles")
    args = parser.parse_args()
    scenes = list_scenes()
    if args.list:
        print(f"{len(scenes)} scene(s) in {SCRIPT}")
        for i, title in enumerate(scenes, 1):
            print(f"  {i}. {title}")
        return
    print(f"{SCRIPT} ({len(scenes)} scenes)")


def main() -> None:
    export_cli()


if __name__ == "__main__":
    main()
