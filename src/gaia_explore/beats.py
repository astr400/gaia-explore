"""Append exploration snapshots to the active video-prompt pack."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from gaia_explore.filters import SliderState, gloss
from gaia_explore.pack import (
    PACK_ENV,
    active_pack_id,
    controls_path,
    pack_dir,
    script_path,
)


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


def _control_row(snap: BeatSnapshot, *, scene_index: int) -> dict:
    return {
        "scene_index": scene_index,
        "title": snap.title,
        "n": snap.n_stars,
        "state": snap.state.as_dict(),
        "scale": snap.scale,
        "camera_eye": snap.camera_eye,
        "narration": snap.narration,
        "pack": active_pack_id(),
        "recorded_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
    }


def append_controls(snap: BeatSnapshot, *, scene_index: int) -> Path:
    path = controls_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    row = _control_row(snap, scene_index=scene_index)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return path


def append_beat(snap: BeatSnapshot) -> tuple[Path, int]:
    script = script_path()
    script.parent.mkdir(parents=True, exist_ok=True)
    existing = script.read_text(encoding="utf-8") if script.is_file() else ""
    if not existing.strip():
        existing = (
            "# Gaia explore — spoken clock (draft)\n\n"
            "Beats recorded from the Dash explorer (visually interesting controls). "
            "Timestamps are placeholders until an external video agent locks a clock. "
            "Shape mirrors astro-manim `narration/script.md`. "
            f"Upload pack: `packs/{active_pack_id()}/`.\n\n"
        )
    idx = _next_scene_index(existing)
    block = format_block(snap, scene_index=idx)
    script.write_text(existing.rstrip() + "\n\n" + block, encoding="utf-8")
    append_controls(snap, scene_index=idx)
    return script, idx


def list_scenes() -> list[str]:
    script = script_path()
    if not script.is_file():
        return []
    return re.findall(r"^## Scene \d+: (.+)$", script.read_text(encoding="utf-8"), re.M)


def last_control() -> dict | None:
    path = controls_path()
    if not path.is_file():
        return None
    last: dict | None = None
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            last = json.loads(line)
    return last


def last_script_block() -> str | None:
    script = script_path()
    if not script.is_file():
        return None
    text = script.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^## Scene \d+:", text, re.M))
    if not matches:
        return None
    start = matches[-1].start()
    return text[start:].strip()


def export_cli() -> None:
    parser = argparse.ArgumentParser(
        description="Inspect recorded beats for the active video-prompt pack"
    )
    parser.add_argument("--list", action="store_true", help="List scene titles")
    parser.add_argument(
        "--last",
        action="store_true",
        help="Dump last controls.jsonl row and last script.md scene block",
    )
    args = parser.parse_args()
    script = script_path()
    controls = controls_path()
    pack = pack_dir()
    scenes = list_scenes()
    print(f"pack={active_pack_id()} ({PACK_ENV}) → {pack}")
    if args.list:
        print(f"{len(scenes)} scene(s) in {script}")
        for i, title in enumerate(scenes, 1):
            print(f"  {i}. {title}")
        return
    if args.last:
        ctrl = last_control()
        if ctrl is None:
            print(f"No rows in {controls}")
        else:
            print(json.dumps(ctrl, indent=2, ensure_ascii=False))
        block = last_script_block()
        if block:
            print("\n--- script.md (last scene) ---\n")
            print(block)
        return
    print(f"{script} ({len(scenes)} scenes)")
    if controls.is_file():
        n = sum(1 for line in controls.read_text(encoding="utf-8").splitlines() if line.strip())
        print(f"{controls} ({n} control row(s))")


def main() -> None:
    export_cli()


if __name__ == "__main__":
    main()
