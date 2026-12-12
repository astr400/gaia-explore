"""Machine mirror of the active pack script.md (archival clock)."""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

from gaia_explore.pack import script_path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = script_path()

# Film end = last subtitle end in script.md (06:30 → 390 s).
FILM_END = 390.0


@dataclass(frozen=True)
class Beat:
    id: str
    absolute_start: float
    absolute_end: float
    clip: str
    local_start: float
    local_end: float
    subtitle: str
    narration: str

    @property
    def duration(self) -> float:
        return self.absolute_end - self.absolute_start


def _clip_local(abs_start: float, abs_end: float, clip_origin: float) -> tuple[float, float]:
    return abs_start - clip_origin, abs_end - clip_origin


# Absolute times match packs/<id>/script.md.
BEATS: dict[str, Beat] = {
    "s1.01": Beat(
        "s1.01", 0, 50, "parent", 0, 50,
        "A representative local parent",
        "We start from a representative draw across the Gaia source catalogue: quality cuts define who remains, but the draw is not a complete luminosity function.",
    ),
    "s2.01": Beat(
        "s2.01", 50, 100, "absolute-mag", 0, 50,
        "Distance modulus to M_G",
        "Parallax turns apparent G into absolute magnitude: M_G equals G plus five log ten of parallax in milliarcseconds, minus ten.",
    ),
    "s3.01": Beat(
        "s3.01", 100, 150, "poe", 0, 50,
        "Raise ϖ over sigma ϖ",
        "Tightening parallax signal-to-noise prefers nearby, bright stars — a Malmquist-like selection that reshapes who appears on the diagram.",
    ),
    "s4.01": Beat(
        "s4.01", 150, 200, "volume", 0, 50,
        "Volume limit d = 1000 / ϖ",
        "A parallax floor is a volume limit: distance in parsecs is a thousand over parallax in milliarcseconds, so the three-dimensional cloud contracts.",
    ),
    "s5.01": Beat(
        "s5.01", 200, 250, "dust", 0, 50,
        "Dust and photometric noise",
        "High latitude and tighter colour errors quiet dust and photometric noise — especially at the red, faint end — without inventing a new stellar population.",
    ),
    "s6.01": Beat(
        "s6.01", 250, 310, "legend", 0, 60,
        "Legend: axes, cuts, biases",
        "The legend names axes, cuts, and sample size, and it marks extreme simplifications: inverse-parallax distances, no extinction map here, and RUWE is not a mass ratio.",
    ),
    "s7.01": Beat(
        "s7.01", 310, 340, "questions", 0, 30,
        "I'm not sure: extinction per star",
        "I'm not sure when a per-star extinction correction reshapes the ridges more than a simple high-latitude cut.",
    ),
    "s7.02": Beat(
        "s7.02", 340, 365, "questions", 30, 55,
        "Nobody is sure: 3D dust",
        "Nobody is sure how to fold a full three-dimensional dust cube into this representative draw without a new selection story.",
    ),
    "s7.03": Beat(
        "s7.03", 365, 390, "questions", 55, 80,
        "I'm not sure: XP / time domain",
        "I'm not sure how XP spectra and epoch light curves would re-rank the features we just tuned with quality and volume cuts.",
    ),
}

SPOKEN_ORDER = (
    "parent",
    "absolute-mag",
    "poe",
    "volume",
    "dust",
    "legend",
    "questions",
)

CUES: dict[str, dict[str, float]] = {}


def clock_enabled() -> bool:
    return os.environ.get("GAIA_EXPLORE_CLOCK", "").strip() in {"1", "true", "yes"}


def beats_for_clip(clip: str) -> list[Beat]:
    return [b for b in BEATS.values() if b.clip == clip]


def script_timestamp_ranges() -> list[tuple[float, float]]:
    text = SCRIPT.read_text(encoding="utf-8")
    pattern = re.compile(
        r"\*\*Timestamp:\*\*\s*`(\d{2}:\d{2})\s*-\s*(\d{2}:\d{2})`"
    )

    def parse(token: str) -> float:
        m, s = token.split(":")
        return int(m) * 60 + float(s)

    return [(parse(a), parse(b)) for a, b in pattern.findall(text)]


def assert_matches_script() -> None:
    ranges = script_timestamp_ranges()
    beats = list(BEATS.values())
    if len(ranges) != len(beats):
        raise AssertionError(
            f"script has {len(ranges)} timestamps, clock has {len(beats)} beats"
        )
    for (start, end), beat in zip(ranges, beats, strict=True):
        if abs(start - beat.absolute_start) > 1e-6 or abs(end - beat.absolute_end) > 1e-6:
            raise AssertionError(
                f"{beat.id}: script {start}-{end} vs clock "
                f"{beat.absolute_start}-{beat.absolute_end}"
            )
    if beats[0].absolute_start != 0:
        raise AssertionError("first beat must start at 0")
    if abs(beats[-1].absolute_end - FILM_END) > 1e-6:
        raise AssertionError(f"film must end at {FILM_END}s, got {beats[-1].absolute_end}")


def write_srt(path: Path | None = None) -> Path:
    dest = path or (ROOT / "media" / "narration" / "spoken.srt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    blocks: list[str] = []
    for i, beat in enumerate(BEATS.values(), start=1):
        blocks.append(
            f"{i}\n"
            f"{_srt_stamp(beat.absolute_start)} --> {_srt_stamp(beat.absolute_end)}\n"
            f"{beat.narration}\n"
        )
    dest.write_text("\n".join(blocks) + "\n", encoding="utf-8")
    return dest


def _srt_stamp(seconds: float) -> str:
    whole = int(seconds)
    millis = int(round((seconds - whole) * 1000))
    if millis >= 1000:
        whole += 1
        millis = 0
    hours, rem = divmod(whole, 3600)
    minutes, secs = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def main() -> None:
    assert_matches_script()
    print(f"check-clock ok ({len(BEATS)} beats, end={FILM_END}s)")


if __name__ == "__main__":
    main()
