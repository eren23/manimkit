"""Title cards and section headers.

These return a `VGroup` of pre-positioned mobjects; you `self.play(FadeIn(...))`
them yourself. They never auto-add to a scene.
"""
from __future__ import annotations

from manim import BOLD, DOWN, NORMAL, Text, UP, VGroup


def title_card(title: str, subtitle: str | None = None,
               title_color: str = "#22D3EE", subtitle_color: str = "#94A3B8",
               title_size: int = 48, subtitle_size: int = 22,
               font: str = "Avenir") -> VGroup:
    """Full-frame centered title card.

    Use as the opening shot of a video. Position it at ORIGIN; sub-elements are
    stacked vertically with sensible spacing.
    """
    title_mob = Text(title, font=font, font_size=title_size,
                     color=title_color, weight=BOLD)
    group = VGroup(title_mob)
    if subtitle:
        sub_mob = Text(subtitle, font=font, font_size=subtitle_size,
                       color=subtitle_color, weight=NORMAL)
        sub_mob.next_to(title_mob, DOWN, buff=0.35)
        group.add(sub_mob)
    return group


def section_header(title: str, color: str = "#22D3EE", size: int = 32,
                   font: str = "Avenir") -> Text:
    """A header for the top edge of a scene. Caller `.to_edge(UP, buff=0.4)` it."""
    return Text(title, font=font, font_size=size, color=color, weight=BOLD)


def outro(message: str, color: str = "#22D3EE", size: int = 36,
          font: str = "Avenir") -> Text:
    """A closing line. Center it, hold for 2-3 seconds, fade out."""
    return Text(message, font=font, font_size=size, color=color, weight=BOLD)
