"""__SCENE_TITLE__ -- opening title card."""
from __future__ import annotations

from manim import DOWN, FadeIn, Scene, UP

from manimkit.themes.__THEME__ import ACCENT, BG, MUTED, fade_out_all
from manimkit.primitives.titles import title_card


class __SCENE_CLASS__(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        card = title_card(
            title="__SCENE_TITLE__",
            subtitle="a short subtitle",
            title_color=ACCENT,
            subtitle_color=MUTED,
        )
        self.play(FadeIn(card, shift=UP * 0.3), run_time=0.9)
        self.wait(2.5)

        fade_out_all(self)
