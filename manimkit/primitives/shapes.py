"""Reusable shape primitives: pills, panels, patch grids."""
from __future__ import annotations

from manim import (
    BOLD,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    RoundedRectangle,
    Square,
    Text,
    UP,
    VGroup,
)


def pill(label: str, color: str, width: float = 2.5, height: float = 0.55,
         label_size: int = 20, fill_opacity: float = 0.15,
         font: str = "Avenir") -> VGroup:
    """A colored rounded rectangle with a centered label. Use for stage names
    in a pipeline diagram, or for header banners."""
    box = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.18,
        stroke_color=color,
        fill_color=color,
        fill_opacity=fill_opacity,
        stroke_width=2,
    )
    text = Text(label, font=font, font_size=label_size, color=color, weight=BOLD)
    text.move_to(box.get_center())
    return VGroup(box, text)


def panel(width: float = 9.0, height: float = 1.5, color: str = "#94A3B8",
          fill_opacity: float = 0.08) -> RoundedRectangle:
    """An empty rounded panel. Use as a container for grouped content."""
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.12,
        stroke_color=color,
        fill_color=color,
        fill_opacity=fill_opacity,
        stroke_width=2,
    )


def patch_grid(rows: int, cols: int, color: str, cell: float = 0.22,
               gap: float = 0.03) -> VGroup:
    """A grid of small squares, all the same color. Useful for showing dense
    feature maps or attention masks."""
    grid = VGroup()
    for row in range(rows):
        for col in range(cols):
            square = Square(side_length=cell, stroke_color=color, stroke_width=1.4)
            square.set_fill(color, opacity=0.10 + 0.02 * ((row + col) % 3))
            square.move_to(
                RIGHT * col * (cell + gap) + DOWN * row * (cell + gap)
            )
            grid.add(square)
    grid.move_to(ORIGIN)
    return grid


def sparse_grid(rows: int, cols: int, color_off: str, color_on: str,
                lit_cells: list[int], cell: float = 0.10,
                gap: float = 0.012) -> VGroup:
    """A grid where most cells are dim and `lit_cells` (indexed row-major) are
    lit in `color_on`. Useful for SAE-style sparse feature visualizations."""
    grid = VGroup()
    lit_set = set(lit_cells)
    for row in range(rows):
        for col in range(cols):
            idx = row * cols + col
            is_lit = idx in lit_set
            c = color_on if is_lit else color_off
            sq = Square(side_length=cell, stroke_color=c, stroke_width=0.5)
            sq.set_fill(c, opacity=0.85 if is_lit else 0.08)
            sq.move_to(
                LEFT * (cols * (cell + gap) * 0.5) + RIGHT * col * (cell + gap)
                + UP * (rows * (cell + gap) * 0.5) + DOWN * row * (cell + gap)
            )
            grid.add(sq)
    return grid
