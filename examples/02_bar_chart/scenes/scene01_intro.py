"""Scene 1 -- frame the question."""
from __future__ import annotations

from manim import FadeIn, Scene, UP

from manimkit.themes.dark import ACCENT, BG, FG, MUTED, fade_out_all
from manimkit.primitives.titles import title_card


class IntroScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        card = title_card(
            title="Which model is winning?",
            subtitle="GSM8K accuracy across 4 systems",
            title_color=ACCENT,
            subtitle_color=MUTED,
        )
        self.play(FadeIn(card, shift=UP * 0.3), run_time=0.9)
        self.wait(2.0)
        fade_out_all(self)
