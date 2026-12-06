"""Preview and assemble spoken cut."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from gaia_explore.clock import SPOKEN_ORDER

ROOT = Path(__file__).resolve().parents[2]

SCENES = {
    "parent": ("scenes/parent.py", "ParentFootprint"),
    "absolute-mag": ("scenes/absolute_mag.py", "AbsoluteMag"),
    "poe": ("scenes/poe.py", "PoeTighten"),
    "volume": ("scenes/volume.py", "VolumeFloor"),
    "dust": ("scenes/dust.py", "DustColour"),
    "legend": ("scenes/legend.py", "Legend"),
    "questions": ("scenes/questions.py", "OpenQuestions"),
}

ORDER = tuple(SCENES.keys())


def _prepare_manim(argv: list[str]) -> None:
    os.chdir(ROOT)
    import pyglet

    pyglet.options["headless"] = True
    pyglet.options["shadow_window"] = False
    sys.argv = argv
    from manimlib.__main__ import main

    main()


def _selection(args: list[str]) -> list[str]:
    if not args:
        return ["parent"]
    if args == ["all"]:
        return list(ORDER)
    if args == ["spoken"]:
        return list(SPOKEN_ORDER)
    unknown = [n for n in args if n not in SCENES]
    if unknown:
        raise SystemExit(f"unknown scene {unknown[0]}. choices: {', '.join(ORDER)}, all, spoken")
    return args


def _run(names: list[str], quality_flag: str, *, clock: bool = False) -> None:
    for name in names:
        path, scene = SCENES[name]
        env = os.environ.copy()
        fallback = str(ROOT / "tex")
        env["TEXINPUTS"] = f"{env.get('TEXINPUTS', '')}:{fallback}//:"
        if clock:
            env["GAIA_EXPLORE_CLOCK"] = "1"
        subprocess.check_call(
            [
                sys.executable,
                "-m",
                "gaia_explore.render",
                "--render-one",
                path,
                scene,
                quality_flag,
            ],
            cwd=ROOT,
            env=env,
        )


def _find_scene_mp4(name: str) -> Path:
    _, class_name = SCENES[name]
    roots = [ROOT / "media", ROOT / "videos", ROOT]
    matches = []
    for base in roots:
        if base.is_dir():
            matches.extend(base.rglob(f"{class_name}.mp4"))
    matches = sorted(set(matches), key=lambda p: p.stat().st_mtime)
    if not matches:
        raise FileNotFoundError(f"no rendered mp4 for {name} ({class_name})")
    return matches[-1]


def _mux_clip(name: str) -> Path:
    from gaia_explore.narrate import NARRATION_DIR

    video = _find_scene_mp4(name)
    wav = NARRATION_DIR / f"{name}.wav"
    out_dir = NARRATION_DIR / "muxed"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{name}.mp4"
    cmd = ["ffmpeg", "-y", "-i", str(video)]
    if wav.is_file():
        cmd += ["-i", str(wav), "-c:v", "copy", "-c:a", "aac", "-shortest"]
    else:
        cmd += ["-c:v", "copy", "-an"]
    cmd.append(str(out))
    subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return out


def preview(argv: list[str] | None = None) -> None:
    argv = list(sys.argv[1:] if argv is None else argv)
    clock = False
    if "--clock" in argv:
        clock = True
        argv.remove("--clock")
    names = _selection(argv)
    _run(names, "-l", clock=clock)


def render_hq(argv: list[str] | None = None) -> None:
    argv = list(sys.argv[1:] if argv is None else argv)
    clock = False
    if "--clock" in argv:
        clock = True
        argv.remove("--clock")
    names = _selection(argv)
    _run(names, "-h", clock=clock)


def assemble_spoken() -> None:
    from gaia_explore.clock import assert_matches_script, write_srt
    from gaia_explore.narrate import NARRATION_DIR

    assert_matches_script()
    _run(list(SPOKEN_ORDER), "-l", clock=True)
    muxed = [_mux_clip(n) for n in SPOKEN_ORDER]
    list_file = NARRATION_DIR / "muxed" / "concat.txt"
    list_file.parent.mkdir(parents=True, exist_ok=True)
    list_file.write_text("".join(f"file '{p.resolve()}'\n" for p in muxed))
    concat_av = NARRATION_DIR / "muxed" / "spoken_av.mp4"
    subprocess.check_call(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-c", "copy", str(concat_av)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    srt = write_srt(NARRATION_DIR / "spoken.srt")
    out = NARRATION_DIR / "spoken.mp4"
    subprocess.check_call(
        [
            "ffmpeg", "-y", "-i", str(concat_av), "-i", str(srt),
            "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text",
            "-metadata:s:s:0", "language=eng",
            "-map", "0:v:0", "-map", "0:a:0?", "-map", "1:0",
            str(out),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"wrote {out}")


def main() -> None:
    if len(sys.argv) >= 2 and sys.argv[1] == "--render-one":
        _, _, path, scene, quality = sys.argv[:5]
        _prepare_manim(["manimgl", path, scene, quality, "-w"])
        return
    preview()


if __name__ == "__main__":
    main()
