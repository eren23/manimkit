"""Dense bar stripes, sparse grids, hex grids.

Helpful for "raw activation" or "feature map" visualizations.
"""
from __future__ import annotations

import math

from manim import DOWN, LEFT, RIGHT, RoundedRectangle, UP, VGroup


def dense_bar_stripe(n: int, color: str, total_width: float = 5.0,
                     height_max: float = 1.4,
                     seed_phase: float = 0.7) -> VGroup:
    """A horizontal stripe of `n` thin vertical bars at pseudo-random heights.

    Deterministic for a given (n, seed_phase) so renders are reproducible
    without random imports.
    """
    bars = VGroup()
    gap = total_width / n
    for i in range(n):
        h = (0.18 + 0.45 * (0.5 + 0.5 * math.sin(i * seed_phase))
             + 0.18 * ((i * 31) % 7) / 6.0) * height_max
        bar = RoundedRectangle(
            width=gap * 0.65,
            height=max(0.05, h),
            corner_radius=0.02,
            stroke_color=color,
            fill_color=color,
            fill_opacity=0.42,
            stroke_width=0.5,
        )
        bar.move_to(LEFT * (total_width / 2) + RIGHT * (i + 0.5) * gap)
        bar.shift(UP * (h / 2 - height_max / 2))
        bars.add(bar)
    return bars


def dense_column(n: int, color: str, height_total: float = 4.0,
                 width: float = 0.42, seed_phase: float = 0.55) -> VGroup:
    """A vertical column of `n` rounded bars at pseudo-random widths.

    Use to depict a dense feature vector. Deterministic for fixed inputs."""
    bars = VGroup()
    gap = height_total / n
    for i in range(n):
        h = (0.25 + 0.55 * (0.5 + 0.5 * math.sin(i * seed_phase + 1.1))) * gap * 0.85
        bar = RoundedRectangle(
            width=width,
            height=max(0.04, h),
            corner_radius=0.02,
            stroke_color=color,
            fill_color=color,
            fill_opacity=0.45,
            stroke_width=0.5,
        )
        bar.move_to(UP * (height_total / 2) + DOWN * (i + 0.5) * gap)
        bars.add(bar)
    return bars
