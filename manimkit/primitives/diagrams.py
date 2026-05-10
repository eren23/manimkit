"""Pipeline diagrams, split layouts, flowcharts."""
from __future__ import annotations

from manim import (
    Arrow,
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


def pipeline_diagram(stages: list[tuple[str, str]], stage_width: float = 1.6,
                     stage_height: float = 0.65, arrow_color: str = "#94A3B8",
                     stroke_width: float = 2.0, gap: float = 0.40,
                     font: str = "Avenir") -> VGroup:
    """Horizontal pipeline: stage1 -> stage2 -> stage3.

    Args:
        stages: list of (label, color_hex) per stage.
        gap:    horizontal space between consecutive stages (used for arrows).
    """
    boxes: list[VGroup] = []
    for label, color in stages:
        box = RoundedRectangle(
            width=stage_width,
            height=stage_height,
            corner_radius=0.10,
            stroke_color=color,
            fill_color=color,
            fill_opacity=0.18,
            stroke_width=2,
        )
        txt = Text(label, font=font, font_size=16, color=color, weight=BOLD)
        txt.move_to(box.get_center())
        boxes.append(VGroup(box, txt))

    row = VGroup(*boxes).arrange(RIGHT, buff=gap)

    arrows: list[Arrow] = []
    for a, b in zip(boxes, boxes[1:]):
        arrows.append(
            Arrow(
                a.get_right(),
                b.get_left(),
                buff=0.05,
                color=arrow_color,
                stroke_width=stroke_width,
                max_tip_length_to_length_ratio=0.18,
            )
        )

    return VGroup(row, *arrows)


def two_column_split(left_content: VGroup, right_content: VGroup,
                     gap: float = 1.2, header_left: str | None = None,
                     header_right: str | None = None,
                     header_color: str = "#22D3EE",
                     font: str = "Avenir") -> VGroup:
    """Stack two pre-built groups side-by-side with optional headers above.

    Caller positions the returned group with .move_to(...).
    """
    half_gap = gap / 2
    left_content.move_to(LEFT * (left_content.width / 2 + half_gap))
    right_content.move_to(RIGHT * (right_content.width / 2 + half_gap))

    parts: list[VGroup] = [left_content, right_content]
    if header_left:
        h_l = Text(header_left, font=font, font_size=22, color=header_color, weight=BOLD)
        h_l.next_to(left_content, UP, buff=0.35)
        parts.append(h_l)
    if header_right:
        h_r = Text(header_right, font=font, font_size=22, color=header_color, weight=BOLD)
        h_r.next_to(right_content, UP, buff=0.35)
        parts.append(h_r)
    return VGroup(*parts)


def three_column_cards(items: list[tuple[str, str, str]],
                       card_width: float = 3.2, card_height: float = 1.6,
                       gap: float = 0.4, font: str = "Avenir") -> VGroup:
    """Three side-by-side cards, one per (title, body, color) tuple. Use for
    closing roadmap / "three takeaways" panels."""
    cards: list[VGroup] = []
    for title, body, color in items:
        card_bg = RoundedRectangle(
            width=card_width,
            height=card_height,
            corner_radius=0.12,
            stroke_color=color,
            fill_color=color,
            fill_opacity=0.10,
            stroke_width=2,
        )
        title_t = Text(title, font=font, font_size=20, color=color, weight=BOLD)
        body_t = Text(body, font=font, font_size=15, color="#F5F7FA", weight=NORMAL)
        title_t.move_to(card_bg.get_center() + UP * 0.30)
        body_t.next_to(title_t, DOWN, buff=0.18)
        cards.append(VGroup(card_bg, title_t, body_t))
    return VGroup(*cards).arrange(RIGHT, buff=gap)


def flow_box(label: str, color: str, width: float = 1.8, height: float = 0.7,
             font: str = "Avenir") -> VGroup:
    """A single boxed stage. Use as the building block for custom flowcharts
    when `pipeline_diagram` is too rigid."""
    box = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.10,
        stroke_color=color,
        fill_color=color,
        fill_opacity=0.18,
        stroke_width=2,
    )
    txt = Text(label, font=font, font_size=16, color=color, weight=BOLD)
    txt.move_to(box.get_center())
    return VGroup(box, txt)
