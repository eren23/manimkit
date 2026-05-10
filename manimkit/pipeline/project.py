"""Project metadata + scene order resolution.

A `project.json` is the single source of truth for a manimkit project:

    {
      "project_id": "my_explainer",
      "title": "My Explainer",
      "subtitle": "Short subtitle",
      "theme": "dark",              // "dark" | "paper"
      "quality": "-ql",             // default render quality
      "tags": ["..."],
      "scene_order": [
        {"file": "scenes/scene01_intro.py", "class": "IntroScene", "title": "Intro"},
        ...
      ]
    }
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class SceneEntry:
    file: str
    class_name: str
    title: str = ""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "SceneEntry":
        return cls(
            file=d["file"],
            class_name=d.get("class") or d.get("class_name") or "",
            title=d.get("title", ""),
        )

    def to_dict(self) -> dict[str, Any]:
        return {"file": self.file, "class": self.class_name, "title": self.title}


@dataclass
class Project:
    project_id: str
    title: str
    project_dir: Path
    subtitle: str = ""
    theme: str = "dark"
    quality: str = "-ql"
    tags: list[str] = field(default_factory=list)
    scene_order: list[SceneEntry] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_path(cls, project_dir: str | Path) -> "Project":
        project_dir = Path(project_dir).resolve()
        config_path = project_dir / "project.json"
        if not config_path.exists():
            raise FileNotFoundError(
                f"no project.json found at {config_path}. "
                f"Run `manimkit new <name>` to scaffold one."
            )
        raw = json.loads(config_path.read_text())
        return cls(
            project_id=raw.get("project_id", project_dir.name),
            title=raw.get("title", project_dir.name),
            subtitle=raw.get("subtitle", ""),
            project_dir=project_dir,
            theme=raw.get("theme", "dark"),
            quality=raw.get("quality", "-ql"),
            tags=list(raw.get("tags", [])),
            scene_order=[SceneEntry.from_dict(s) for s in raw.get("scene_order", [])],
            raw=raw,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "project_id": self.project_id,
            "title": self.title,
            "subtitle": self.subtitle,
            "theme": self.theme,
            "quality": self.quality,
            "tags": self.tags,
            "scene_order": [s.to_dict() for s in self.scene_order],
        }

    def save(self) -> Path:
        path = self.project_dir / "project.json"
        path.write_text(json.dumps(self.to_dict(), indent=2) + "\n")
        return path


def load_project(project_dir: str | Path) -> Project:
    """Convenience alias for `Project.from_path`."""
    return Project.from_path(project_dir)


def find_project(search_root: str | Path, slug: str) -> Path:
    """Locate a project directory by slug, searching common roots.

    Order:
      1. `<search_root>/<slug>/`
      2. `<search_root>/projects/<slug>/`
      3. `<search_root>/examples/<slug>/`
    """
    search_root = Path(search_root)
    candidates = [
        search_root / slug,
        search_root / "projects" / slug,
        search_root / "examples" / slug,
    ]
    for c in candidates:
        if (c / "project.json").exists():
            return c.resolve()
    raise FileNotFoundError(
        f"project '{slug}' not found under {search_root} "
        f"(checked: {', '.join(str(c) for c in candidates)})"
    )
