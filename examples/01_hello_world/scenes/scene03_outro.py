"""Scene 3 -- outro."""
from __future__ import annotations

from manim import FadeIn, Scene, UP

from manimkit.themes.dark import ACCENT, BG, GOOD, fade_out_all
from manimkit.primitives.titles import outro


class OutroScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        msg = outro("now go build something", color=ACCENT, size=42)
        self.play(FadeIn(msg, shift=UP * 0.2), run_time=0.8)
        self.wait(2.0)

        fade_out_all(self)
