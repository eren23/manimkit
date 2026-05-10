"""manimkit -- an agent-friendly toolkit for Manim explainer videos.

Public API surface. Import this once at the top of any scene file:

    from manimkit import dark, paper, primitives
    from manimkit.themes.dark import BG, FG, ACCENT, title_text, body_text, fade_out_all

The package is organized so each module is independently importable, which keeps
agent-generated scene code short and predictable.
"""
from __future__ import annotations

__version__ = "0.1.0"

# Convenient re-exports for the common case of "import a theme + a primitive
# helper". Power users should import from the submodules directly.
from manimkit.themes import dark, paper  # noqa: F401
from manimkit.primitives import (  # noqa: F401
    arrows,
    callouts,
    charts,
    code,
    diagrams,
    grids,
    math,
    shapes,
    text,
    titles,
    transitions,
)

__all__ = [
    "__version__",
    "dark",
    "paper",
    "arrows",
    "callouts",
    "charts",
    "code",
    "diagrams",
    "grids",
    "math",
    "shapes",
    "text",
    "titles",
    "transitions",
]
