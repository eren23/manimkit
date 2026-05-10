"""Code blocks rendered as Text.

Manim ships a `Code` mobject backed by Pygments, but it's heavyweight and its
defaults look out of place against the manimkit themes. This module renders
code as a monospace `Text` and lets you highlight specific lines.

Trade-off: no syntax coloring out of the box. Pass per-line colors via the
`line_colors` argument if you want to call out specific lines.
"""
from __future__ import annotations

from manim import (
    BOLD,
    DOWN,
    LEFT,
    NORMAL,
    RIGHT,
    RoundedRectangle,
    Text,
    UP,
    VGroup,
)


def code_block(lines: list[str], color: str = "#F5F7FA",
               highlight_color: str = "#22D3EE",
               highlight_lines: list[int] | None = None,
               line_size: int = 16, font: str = "Menlo",
               padding: float = 0.30) -> VGroup:
    """A monospace code block with optional per-line highlight color.

    Args:
        lines: source code lines (no trailing newlines).
        highlight_lines: zero-indexed line numbers to render in `highlight_color`.
    """
    highlight_set = set(highlight_lines or [])
    line_mobs = []
    for i, line in enumerate(lines):
        c = highlight_color if i in highlight_set else color
        weight = BOLD if i in highlight_set else NORMAL
        line_mobs.append(
            Text(line if line else " ", font=font, font_size=line_size,
                 color=c, weight=weight)
        )

    group = VGroup(*line_mobs)
    for i, item in enumerate(line_mobs[1:], 1):
        item.next_to(line_mobs[i - 1], DOWN, buff=0.10).align_to(line_mobs[0], LEFT)

    # Optional background panel
    bg = RoundedRectangle(
        width=group.width + 2 * padding,
        height=group.height + 2 * padding,
        corner_radius=0.10,
        stroke_color="#94A3B8",
        fill_color="#0D1117",
        fill_opacity=0.40,
        stroke_width=1.0,
    )
    bg.move_to(group.get_center())
    return VGroup(bg, group)


def inline_code(text: str, color: str = "#A3E635",
                size: int = 18, font: str = "Menlo") -> Text:
    """A short inline code snippet (variable name, function call, etc.)."""
    return Text(text, font=font, font_size=size, color=color, weight=BOLD)
