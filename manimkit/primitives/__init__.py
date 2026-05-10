"""Reusable scene primitives. Each submodule is small and focused so agents
can import only what they need:

    from manimkit.primitives.titles import title_card
    from manimkit.primitives.charts import bar_chart

Submodules:
- titles      title cards, section headers, outros
- text        title/body/caption text helpers
- shapes      pills, panels, rounded rectangles, patch grids
- arrows      arrows, leader lines
- charts      bar / line charts, complexity bars
- diagrams    pipeline diagrams, two-column splits, flowcharts
- code        code blocks with optional line highlights
- math        matrix mobs, equation steps, indicate-term helpers
- grids       dense bar stripes, sparse feature grids
- callouts    annotated labels with leader lines to targets
- transitions fade_out_all, scene_break helpers
"""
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
