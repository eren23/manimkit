"""Single-scene render via `python -m manim render`.

We shell out to manim rather than calling the renderer API directly so that
errors surface in their familiar form and the user can rerun the same command
manually for debugging.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from manimkit.pipeline.project import SceneEntry
from manimkit.pipeline.quality import resolve_quality


def render_scene(project_dir: str | Path, scene: SceneEntry,
                 quality: str = "-ql",
                 python_bin: str | None = None,
                 verbose: bool = True) -> Path:
    """Render a single scene. Returns the path to the produced mp4.

    Args:
        project_dir: directory containing the project.
        scene: SceneEntry describing file/class.
        quality: any flag accepted by `resolve_quality`.
        python_bin: override the interpreter; defaults to sys.executable.
    """
    project_dir = Path(project_dir).resolve()
    canonical_quality = resolve_quality(quality)

    py = python_bin or sys.executable
    scene_file = project_dir / scene.file
    if not scene_file.exists():
        raise FileNotFoundError(f"scene file not found: {scene_file}")

    media_dir = project_dir / "media"
    command = [
        py, "-m", "manim", "render",
        "--media_dir", str(media_dir),
        str(scene_file),
        scene.class_name,
        canonical_quality,
        "--format", "mp4",
    ]

    if verbose:
        print(f"Rendering {scene.file}::{scene.class_name} ({canonical_quality})")
    subprocess.run(command, check=True, cwd=project_dir)

    out = latest_render_for(project_dir, scene.file, canonical_quality)
    if out is None:
        raise FileNotFoundError(
            f"manim returned 0 but no mp4 found for {scene.file} "
            f"at {canonical_quality}"
        )
    return out


def latest_render_for(project_dir: Path, scene_file: str,
                      quality: str) -> Path | None:
    """Return the most recently produced mp4 for a scene at a given quality."""
    from manimkit.pipeline.quality import resolution_for

    resolution = resolution_for(quality)
    scene_stem = Path(scene_file).stem
    render_dir = project_dir / "media" / "videos" / scene_stem / resolution
    if not render_dir.exists():
        return None
    candidates = [p for p in render_dir.glob("*.mp4") if p.is_file()]
    if not candidates:
        return None
    return max(candidates, key=lambda p: p.stat().st_mtime)


def ensure_manim_available() -> bool:
    """Quick check: is the manim CLI runnable? Useful for the CLI to bail
    early with a clear message."""
    if shutil.which("manim") is not None:
        return True
    # python -m manim also works.
    try:
        subprocess.run(
            [sys.executable, "-m", "manim", "--version"],
            check=True, capture_output=True,
        )
        return True
    except Exception:
        return False
