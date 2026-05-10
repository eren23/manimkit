"""Arrows and leader lines."""
from __future__ import annotations

from manim import Arrow, DashedLine, Line


def arrow_between(left, right, color: str = "#94A3B8", buff: float = 0.14,
                  stroke_width: float = 2.5,
                  max_tip_length_to_length_ratio: float = 0.18) -> Arrow:
    """A short arrow that anchors to `left.get_right()` -> `right.get_left()`.

    Works for any two mobjects laid out horizontally."""
    return Arrow(
        left.get_right(),
        right.get_left(),
        buff=buff,
        color=color,
        stroke_width=stroke_width,
        max_tip_length_to_length_ratio=max_tip_length_to_length_ratio,
    )


def arrow_vertical(bottom, top, color: str = "#94A3B8", buff: float = 0.14,
                   stroke_width: float = 2.5) -> Arrow:
    """An up-pointing arrow from `bottom.get_top()` to `top.get_bottom()`."""
    return Arrow(
        bottom.get_top(),
        top.get_bottom(),
        buff=buff,
        color=color,
        stroke_width=stroke_width,
        max_tip_length_to_length_ratio=0.18,
    )


def dashed_arrow(start, end, color: str = "#94A3B8",
                 stroke_width: float = 2.0) -> DashedLine:
    """A dashed line between two points/mobjects. Use for "optional" or
    "conceptual" connections."""
    if hasattr(start, "get_center"):
        start = start.get_right()
    if hasattr(end, "get_center"):
        end = end.get_left()
    return DashedLine(start, end, color=color, stroke_width=stroke_width)


def leader_line(target_point, callout_mob, color: str = "#94A3B8",
                stroke_width: float = 1.5) -> Line:
    """A thin line from a target xy point to a callout's left edge. Use in
    pair with `callouts.callout()`."""
    if hasattr(target_point, "get_center"):
        target_point = target_point.get_center()
    return Line(
        target_point,
        callout_mob.get_left(),
        color=color,
        stroke_width=stroke_width,
    )
