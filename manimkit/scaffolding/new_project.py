"""Create a fresh project directory with project.json, an empty scenes/ dir,
and a placeholder first scene.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from manimkit.scaffolding.new_scene import SCENE_TEMPLATES, new_scene


def _slugify(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9_\- ]", "", name).strip()
    s = re.sub(r"\s+", "_", s).lower()
    return s or "project"


def new_project(name: str, root: str | Path = ".", theme: str = "dark",
                quality: str = "-ql",
                first_scene_template: str = "title") -> Path:
    """Create a new manimkit project under `root`.

    Args:
        name: project title (will be slugified for directory name).
        root: parent directory to create the project under.
        theme: "dark" or "paper" -- written into project.json and used by
               the first scene template.
        quality: default render quality flag.
        first_scene_template: which template to use for scene01. One of
               `SCENE_TEMPLATES` keys ("title", "blank", "diagram", "chart").

    Returns the absolute path to the new project directory.
    """
    if theme not in ("dark", "paper"):
        raise ValueError(f"theme must be 'dark' or 'paper', got '{theme}'")
    if first_scene_template not in SCENE_TEMPLATES:
        raise ValueError(
            f"unknown template '{first_scene_template}'. "
            f"Choose one of: {', '.join(SCENE_TEMPLATES)}"
        )

    slug = _slugify(name)
    project_dir = (Path(root) / slug).resolve()
    if project_dir.exists():
        raise FileExistsError(
            f"directory already exists: {project_dir}. "
            f"Choose a different name or remove the directory."
        )
    project_dir.mkdir(parents=True)
    (project_dir / "scenes").mkdir()
    (project_dir / "outputs").mkdir()
    (project_dir / "notes").mkdir()

    # project.json
    config: dict[str, Any] = {
        "project_id": slug,
        "title": name,
        "subtitle": "",
        "theme": theme,
        "quality": quality,
        "tags": [],
        "scene_order": [],
    }
    (project_dir / "project.json").write_text(json.dumps(config, indent=2) + "\n")

    # First scene from template
    new_scene(
        project_dir=project_dir,
        slug="intro",
        template=first_scene_template,
        title="Intro",
        theme=theme,
    )

    # .gitignore so people don't accidentally check media/outputs in
    gitignore = project_dir / ".gitignore"
    gitignore.write_text(
        "media/\noutputs/\n__pycache__/\n*.pyc\n.DS_Store\n"
    )

    return project_dir
