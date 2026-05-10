"""Scene 1 -- title card."""
from __future__ import annotations

from manim import FadeIn, Scene, UP

from manimkit.themes.dark import ACCENT, BG, MUTED, fade_out_all
from manimkit.primitives.titles import title_card


class TitleScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        card = title_card(
            title="Hello, manimkit",
            subtitle="The minimal three-scene video",
            title_color=ACCENT,
            subtitle_color=MUTED,
        )
        self.play(FadeIn(card, shift=UP * 0.3), run_time=0.9)
        self.wait(2.0)

        fade_out_all(self)
