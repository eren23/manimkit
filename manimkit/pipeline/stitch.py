"""Stitch per-scene mp4s into one final via ffmpeg's concat demuxer.

Writes a `concat_<resolution>.txt` manifest into the project's `outputs/`
directory and runs `ffmpeg -f concat -safe 0 -i ... -c copy <final>.mp4`.

`-c copy` keeps re-encoding off; all source mp4s must share codec/resolution.
This is true when all scenes are rendered at the same quality flag.
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from manimkit.pipeline.project import Project, SceneEntry
from manimkit.pipeline.quality import resolution_for
from manimkit.pipeline.render import latest_render_for


def stitch_outputs(project: Project, quality: str = "-ql") -> Path:
    """Stitch all scenes listed in `project.scene_order` at the given quality.

    Each scene mp4 must already exist (rendered via `render_scene`).
    """
    project_dir = project.project_dir
    resolution = resolution_for(quality)
    outputs_dir = project_dir / "outputs"
    outputs_dir.mkdir(parents=True, exist_ok=True)

    concat_path = outputs_dir / f"concat_{resolution}.txt"
    lines: list[str] = []
    for scene in project.scene_order:
        rendered = latest_render_for(project_dir, scene.file, quality)
        if rendered is None:
            raise FileNotFoundError(
                f"missing render for {scene.file} at {resolution}; "
                f"run `manimkit render` first."
            )
        lines.append(f"file '{rendered.resolve()}'")
    concat_path.write_text("\n".join(lines) + "\n")

    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise FileNotFoundError(
            "ffmpeg is required to stitch scenes but was not found on PATH. "
            "Install it (e.g. `brew install ffmpeg`) and retry."
        )

    final_path = outputs_dir / f"final_{resolution}.mp4"
    command = [
        ffmpeg, "-y",
        "-f", "concat", "-safe", "0",
        "-i", str(concat_path),
        "-c", "copy",
        str(final_path),
    ]
    print(f"Stitching {project.project_id} -> {final_path}")
    subprocess.run(command, check=True, cwd=project_dir)
    return final_path
