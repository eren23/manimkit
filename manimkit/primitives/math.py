"""Math helpers: matrix mobjects, equation transforms, term indicators.

Wrappers around Manim's TeX system. Render times scale with TeX complexity,
so prefer simple symbols for fast iteration.
"""
from __future__ import annotations

from manim import (
    Indicate,
    MathTex,
    Matrix,
    Scene,
    Tex,
    TransformMatchingTex,
)


def matrix_mob(rows: list[list[str]], color: str = "#F5F7FA",
               bracket_color: str = "#94A3B8") -> Matrix:
    """A LaTeX matrix mobject. Pass entries as strings (numbers or symbols)."""
    m = Matrix(rows, left_bracket=r"[", right_bracket=r"]")
    m.set_color(color)
    if hasattr(m, "get_brackets"):
        for b in m.get_brackets():
            b.set_color(bracket_color)
    return m


def equation(tex: str, color: str = "#F5F7FA", size: int = 36) -> MathTex:
    """A MathTex equation. Use `transform_equation` to morph between two."""
    eq = MathTex(tex, color=color, font_size=size)
    return eq


def transform_equation(scene: Scene, from_eq: MathTex, to_eq: MathTex,
                       run_time: float = 1.2) -> None:
    """Transform `from_eq` into `to_eq`, preserving matching tex tokens."""
    to_eq.move_to(from_eq.get_center())
    scene.play(TransformMatchingTex(from_eq, to_eq), run_time=run_time)


def indicate_term(scene: Scene, tex_mobject, indices: list[int],
                  color: str = "#FB923C",
                  scale_factor: float = 1.18,
                  run_time: float = 0.8) -> None:
    """Indicate (briefly highlight) one or more submobject indices of a
    MathTex / Tex. Use to draw the eye to a specific term in an equation."""
    targets = [tex_mobject[i] for i in indices]
    scene.play(*[Indicate(t, color=color, scale_factor=scale_factor)
                 for t in targets], run_time=run_time)


def labeled_arrow_for_term(tex_mobject, index: int, label: str,
                           color: str = "#FB923C") -> "tuple":
    """Return (arrow, label_mob) pointing at a submobject of a Tex. Caller
    plays them in. Useful for "here's the term that matters" beats."""
    from manim import Arrow, BOLD, DOWN, Text

    target = tex_mobject[index]
    label_mob = Text(label, font="Avenir", font_size=18, color=color, weight=BOLD)
    label_mob.next_to(target, DOWN, buff=0.5)
    arrow = Arrow(
        label_mob.get_top(),
        target.get_bottom(),
        buff=0.10,
        color=color,
        stroke_width=2.5,
        max_tip_length_to_length_ratio=0.18,
    )
    return arrow, label_mob
