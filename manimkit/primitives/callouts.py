"""Annotated callouts with leader lines.

Use when you want to label a specific cell in a grid, a specific bar in a
chart, or a specific token in a sequence.
"""
from __future__ import annotations

from manim import BOLD, DOWN, LEFT, Line, NORMAL, RIGHT, Text, UP, VGroup


def callout(title: str, desc: str | None = None, color: str = "#C084FC",
            title_size: int = 15, desc_size: int = 13,
            font: str = "Avenir") -> VGroup:
    """A two-line callout text block: title in `color` (bold), optional
    description in white below."""
    title_mob = Text(title, font=font, font_size=title_size, color=color, weight=BOLD)
    group = VGroup(title_mob)
    if desc:
        desc_mob = Text(desc, font=font, font_size=desc_size, color="#F5F7FA", weight=NORMAL)
        desc_mob.next_to(title_mob, DOWN, buff=0.08)
        group.add(desc_mob)
    return group


def annotated_callout(target_point, title: str, desc: str | None = None,
                      offset: tuple[float, float] = (2.0, 1.0),
                      color: str = "#C084FC",
                      line_stroke: float = 1.5) -> VGroup:
    """A pair of (leader_line, callout_block) anchored to a target xy point
    with the callout offset by `offset` from the target.

    Returns a VGroup containing both. Caller plays it in.
    """
    if hasattr(target_point, "get_center"):
        target_point = target_point.get_center()
    tx, ty = target_point[0], target_point[1]
    callout_block = callout(title, desc, color=color)
    callout_block.move_to([tx + offset[0], ty + offset[1], 0])

    leader = Line(
        [tx, ty, 0],
        callout_block.get_left() + LEFT * 0.05,
        color=color,
        stroke_width=line_stroke,
    )
    return VGroup(leader, callout_block)
