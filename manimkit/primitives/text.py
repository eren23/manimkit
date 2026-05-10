"""Theme-agnostic text helpers.

The theme modules (`manimkit.themes.dark`, `manimkit.themes.paper`) already
expose `title_text` / `body_text` / `caption_text` factories pre-set to the
theme's colors. These helpers here are color-agnostic versions for when you
want to mix-and-match.
"""
from __future__ import annotations

from manim import BOLD, NORMAL, Text


def text(text: str, size: int = 24, color: str = "#F5F7FA",
         weight: str = NORMAL, font: str = "Avenir") -> Text:
    """Theme-agnostic text. Pass any hex color."""
    return Text(text, font=font, font_size=size, color=color, weight=weight)


def title(text_str: str, size: int = 34, color: str = "#F5F7FA",
          font: str = "Avenir") -> Text:
    """Bold title text."""
    return Text(text_str, font=font, font_size=size, color=color, weight=BOLD)


def caption(text_str: str, size: int = 16, color: str = "#94A3B8",
            font: str = "Avenir") -> Text:
    """Muted caption text."""
    return Text(text_str, font=font, font_size=size, color=color, weight=NORMAL)


def paragraph(lines: list[str], size: int = 20, color: str = "#F5F7FA",
              line_spacing: float = 0.18, font: str = "Avenir"):
    """A multi-line paragraph as a VGroup. Each line wraps automatically only
    if you split it yourself -- this helper just stacks pre-broken lines."""
    from manim import DOWN, LEFT, VGroup

    items = [Text(ln, font=font, font_size=size, color=color, weight=NORMAL)
             for ln in lines]
    group = VGroup(*items)
    for i, item in enumerate(items[1:], 1):
        item.next_to(items[i - 1], DOWN, buff=line_spacing).align_to(items[0], LEFT)
    return group
