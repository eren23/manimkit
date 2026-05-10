"""Scene 3 -- single-line takeaway."""
from __future__ import annotations

from manim import FadeIn, Scene, UP

from manimkit.themes.dark import BG, GOOD, fade_out_all
from manimkit.primitives.titles import outro


class TakeawayScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG
        msg = outro("ensemble wins  -- 83% vs 71% RAG", color=GOOD, size=36)
        self.play(FadeIn(msg, shift=UP * 0.2), run_time=0.8)
        self.wait(2.0)
        fade_out_all(self)
