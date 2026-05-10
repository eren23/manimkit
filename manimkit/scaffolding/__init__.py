"""Project / scene scaffolding.

- `new_project`  create a fresh project directory from a template.
- `new_scene`    add a new scene file to an existing project from a template.
"""
from manimkit.scaffolding.new_project import new_project  # noqa: F401
from manimkit.scaffolding.new_scene import SCENE_TEMPLATES, new_scene  # noqa: F401

__all__ = ["new_project", "new_scene", "SCENE_TEMPLATES"]
