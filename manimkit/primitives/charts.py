"""Bar / line / complexity charts.

These return composable VGroups -- no scene-level side effects. Animate them
with `GrowFromEdge` and friends in your scene."""
from __future__ import annotations

import math

from manim import (
    BOLD,
    DOWN,
    LEFT,
    Line,
    NORMAL,
    RIGHT,
    RoundedRectangle,
    Text,
    UP,
    VGroup,
)


def bar_chart(values: list[float], labels: list[str], colors: list[str] | None = None,
              max_value: float | None = None, height: float = 3.0,
              bar_width: float = 0.6, gap: float = 0.5,
              show_value_labels: bool = True, label_size: int = 14,
              font: str = "Avenir") -> VGroup:
    """A grouped bar chart. Bars grow from a baseline at y=0 of the returned
    VGroup. Caller positions the whole group with .move_to(...).

    Args:
        values: numeric heights, one per bar.
        labels: x-axis labels, one per bar.
        colors: hex colors per bar; defaults to a single accent if None.
        max_value: scale ceiling; defaults to max(values).
        height: pixel-units height the largest bar should reach.
        show_value_labels: print the numeric value above each bar.
    """
    if colors is None:
        colors = ["#22D3EE"] * len(values)
    if max_value is None:
        max_value = max(values) if values else 1.0
    if max_value <= 0:
        max_value = 1.0

    group = VGroup()
    n = len(values)
    total_w = n * (bar_width + gap) - gap
    start_x = -total_w / 2 + bar_width / 2

    for i, (v, lbl, col) in enumerate(zip(values, labels, colors)):
        h = max(0.04, (v / max_value) * height)
        bar = RoundedRectangle(
            width=bar_width,
            height=h,
            corner_radius=0.05,
            stroke_color=col,
            fill_color=col,
            fill_opacity=0.5,
            stroke_width=2,
        )
        x = start_x + i * (bar_width + gap)
        bar.move_to([x, h / 2, 0])

        x_label = Text(lbl, font=font, font_size=label_size, color=col, weight=BOLD)
        x_label.next_to(bar, DOWN, buff=0.12)

        group.add(bar, x_label)
        if show_value_labels:
            v_label = Text(
                f"{v:.2f}" if isinstance(v, float) and v != int(v) else f"{int(v)}",
                font=font, font_size=label_size, color=col, weight=NORMAL,
            )
            v_label.next_to(bar, UP, buff=0.08)
            group.add(v_label)

    return group


def grouped_bars(value_groups: list[tuple[float, ...]], labels: list[str],
                 series_colors: list[str], series_names: list[str] | None = None,
                 max_value: float | None = None, height: float = 2.6,
                 bar_width: float = 0.32, group_gap: float = 1.55,
                 font: str = "Avenir") -> VGroup:
    """A clustered bar chart: each label has multiple series (e.g. v1/v2/v3).

    Args:
        value_groups: list of (s1, s2, s3) tuples, one per label.
        labels: x-axis labels.
        series_colors: one hex color per series.
        series_names: optional legend names; not rendered here, caller adds.
        max_value: ceiling; defaults to max across all series.
    """
    if max_value is None:
        max_value = max(max(g) for g in value_groups) or 1.0

    group = VGroup()
    n_series = len(series_colors)
    for i, (vals, lbl) in enumerate(zip(value_groups, labels)):
        center_x = i * group_gap - (len(value_groups) - 1) * group_gap / 2
        for s, (v, col) in enumerate(zip(vals, series_colors)):
            h = max(0.04, (v / max_value) * height)
            bar = RoundedRectangle(
                width=bar_width,
                height=h,
                corner_radius=0.04,
                stroke_color=col,
                fill_color=col,
                fill_opacity=0.5,
                stroke_width=1.5,
            )
            offset = (s - (n_series - 1) / 2) * (bar_width + 0.06)
            bar.move_to([center_x + offset, h / 2, 0])
            v_lbl = Text(f"{v:.2f}", font=font, font_size=10, color=col)
            v_lbl.next_to(bar, UP, buff=0.05)
            group.add(bar, v_lbl)
        x_label = Text(lbl, font=font, font_size=14, color="#F5F7FA", weight=BOLD)
        x_label.move_to([center_x, -0.30, 0])
        group.add(x_label)
    return group


def complexity_bar(label: str, length_units: float = 4.0, color: str = "#FB923C",
                   thickness: float = 0.30, font: str = "Avenir") -> VGroup:
    """A horizontal "complexity / cost" bar with a label.

    Useful for showing relative compute / memory / latency between methods.
    """
    bar = RoundedRectangle(
        width=length_units,
        height=thickness,
        corner_radius=0.08,
        stroke_color=color,
        fill_color=color,
        fill_opacity=0.55,
        stroke_width=2,
    )
    text = Text(label, font=font, font_size=14, color=color, weight=BOLD)
    text.next_to(bar, LEFT, buff=0.2)
    return VGroup(text, bar)


def axes_2d(x_range: tuple[float, float], y_range: tuple[float, float],
            width: float = 9.0, height: float = 5.0,
            color: str = "#94A3B8") -> VGroup:
    """A pair of lines + tick labels forming simple 2D axes. Caller positions
    it with .move_to(...). Returns (group, x_axis_line, y_axis_line, ...).
    """
    x_axis = Line(
        LEFT * width / 2 + DOWN * height / 2,
        RIGHT * width / 2 + DOWN * height / 2,
        color=color, stroke_width=2,
    )
    y_axis = Line(
        LEFT * width / 2 + DOWN * height / 2,
        LEFT * width / 2 + UP * height / 2,
        color=color, stroke_width=2,
    )
    return VGroup(x_axis, y_axis)
