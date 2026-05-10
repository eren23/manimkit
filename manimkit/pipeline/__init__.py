"""Render and stitch pipeline.

- `quality`   QUALITY_TO_RESOLUTION map and quality helpers.
- `project`   project.json reader / writer / resolver.
- `render`    render a single scene via `python -m manim`.
- `stitch`    concatenate per-scene mp4s into a final via ffmpeg.
"""
from manimkit.pipeline.project import (  # noqa: F401
    Project,
    SceneEntry,
    find_project,
    load_project,
)
from manimkit.pipeline.quality import (  # noqa: F401
    QUALITY_TO_RESOLUTION,
    resolve_quality,
)
from manimkit.pipeline.render import render_scene  # noqa: F401
from manimkit.pipeline.stitch import stitch_outputs  # noqa: F401

__all__ = [
    "Project",
    "SceneEntry",
    "find_project",
    "load_project",
    "QUALITY_TO_RESOLUTION",
    "resolve_quality",
    "render_scene",
    "stitch_outputs",
]
