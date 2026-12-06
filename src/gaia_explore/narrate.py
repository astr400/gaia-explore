"""TTS WAVs for spoken clips (edge-tts)."""

from __future__ import annotations

import asyncio
import re
import subprocess
import wave
from pathlib import Path

from gaia_explore.clock import SPOKEN_ORDER, assert_matches_script, beats_for_clip

ROOT = Path(__file__).resolve().parents[2]
NARRATION_DIR = ROOT / "media" / "narration"
VOICE = "en-US-GuyNeural"


def speak_for_tts(text: str) -> str:
    return re.sub(r"\bxi\b", "ksi", text, flags=re.IGNORECASE)


async def _synthesize(text: str, dest: Path) -> None:
    import edge_tts

    communicate = edge_tts.Communicate(speak_for_tts(text), VOICE)
    await communicate.save(str(dest))


def _wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def _silence_pad(src: Path, dest: Path, target_s: float) -> None:
    dur = _wav_duration(src)
    pad = max(0.0, target_s - dur)
    if pad < 1e-3:
        dest.write_bytes(src.read_bytes())
        return
    subprocess.check_call(
        [
            "ffmpeg", "-y", "-i", str(src),
            "-af", f"apad=pad_dur={pad:.3f}",
            str(dest),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


async def _narrate_all() -> None:
    assert_matches_script()
    NARRATION_DIR.mkdir(parents=True, exist_ok=True)
    for clip in SPOKEN_ORDER:
        beats = beats_for_clip(clip)
        parts: list[Path] = []
        for beat in beats:
            raw = NARRATION_DIR / f"{beat.id}.mp3"
            await _synthesize(beat.narration, raw)
            wav = NARRATION_DIR / f"{beat.id}.wav"
            subprocess.check_call(
                ["ffmpeg", "-y", "-i", str(raw), str(wav)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            padded = NARRATION_DIR / f"{beat.id}_pad.wav"
            _silence_pad(wav, padded, beat.duration)
            parts.append(padded)
        # concat beat wavs into clip wav
        list_file = NARRATION_DIR / f"{clip}_concat.txt"
        list_file.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
        out = NARRATION_DIR / f"{clip}.wav"
        subprocess.check_call(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-c", "copy", str(out)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print(f"wrote {out}")
    from gaia_explore.clock import write_srt

    print(f"wrote {write_srt()}")


def main() -> None:
    asyncio.run(_narrate_all())


if __name__ == "__main__":
    main()
