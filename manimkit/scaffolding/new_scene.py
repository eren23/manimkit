"""Add a new scene file to a project from a template.

Templates live in `manimkit/scaffolding/templates/*.py.tpl`. Each template is
a Python file with `__SCENE_CLASS__`, `__SCENE_TITLE__`, `__THEME__` literal
substitution markers.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from manimkit.pipeline.project import Project, SceneEntry

# Map short template name -> filename in templates/
SCENE_TEMPLATES = {
    "title": "scene_title.py.tpl",
    "blank": "scene_blank.py.tpl",
    "diagram": "scene_diagram.py.tpl",
    "chart": "scene_chart.py.tpl",
    "code": "scene_code.py.tpl",
    "callout": "scene_callout.py.tpl",
}


_TEMPLATES_DIR = Path(__file__).parent / "templates"


def _next_scene_number(scenes_dir: Path) -> int:
    """Return the next available scene NN prefix, e.g. 01, 02, ..."""
    max_n = 0
    for p in scenes_dir.glob("scene*.py"):
        m = re.match(r"scene(\d+)_", p.name)
        if m:
            max_n = max(max_n, int(m.group(1)))
    return max_n + 1


def _slug_to_class(slug: str) -> str:
    """`my_intro` -> `MyIntroScene`."""
    parts = re.split(r"[_\-\s]+", slug)
    return "".join(p.capitalize() for p in parts if p) + "Scene"


def new_scene(project_dir: str | Path, slug: str, template: str = "blank",
              title: str | None = None, theme: str | None = None) -> Path:
    """Create a new scene file and register it in project.json.

    Args:
        project_dir: path to an existing manimkit project.
        slug: short descriptive name (e.g. "intro", "method"). Becomes part
              of the filename `sceneNN_<slug>.py` and the class name.
        template: one of `SCENE_TEMPLATES` keys.
        title: human-readable scene title for project.json (defaults to slug).
        theme: override the project's theme for this one scene.

    Returns absolute path to the new scene file.
    """
    project_dir = Path(project_dir).resolve()
    project = Project.from_path(project_dir)
    scenes_dir = project_dir / "scenes"
    scenes_dir.mkdir(exist_ok=True)

    if template not in SCENE_TEMPLATES:
        raise ValueError(
            f"unknown template '{template}'. "
            f"Choose one of: {', '.join(SCENE_TEMPLATES)}"
        )

    n = _next_scene_number(scenes_dir)
    filename = f"scene{n:02d}_{slug}.py"
    scene_path = scenes_dir / filename
    if scene_path.exists():
        raise FileExistsError(f"scene file already exists: {scene_path}")

    class_name = _slug_to_class(slug)
    title = title or slug
    theme = theme or project.theme

    tpl_path = _TEMPLATES_DIR / SCENE_TEMPLATES[template]
    if not tpl_path.exists():
        raise FileNotFoundError(f"template file missing: {tpl_path}")
    body = tpl_path.read_text()
    body = (body
            .replace("__SCENE_CLASS__", class_name)
            .replace("__SCENE_TITLE__", title)
            .replace("__THEME__", theme))
    scene_path.write_text(body)

    # Update project.json
    project.scene_order.append(SceneEntry(
        file=f"scenes/{filename}",
        class_name=class_name,
        title=title,
    ))
    project.save()
    return scene_path
