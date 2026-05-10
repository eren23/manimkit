"""__SCENE_TITLE__ -- pipeline diagram example."""
from __future__ import annotations

from manim import DOWN, FadeIn, Scene, UP

from manimkit.themes.__THEME__ import (
    ACCENT,
    ACCENT_2,
    BG,
    DETAIL,
    MUTED,
    body_text,
    fade_out_all,
    title_text,
)
from manimkit.primitives.diagrams import pipeline_diagram


class __SCENE_CLASS__(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        title = title_text("__SCENE_TITLE__", size=30, color=ACCENT)
        title.to_edge(UP, buff=0.5)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.5)

        # Stage pipeline. Edit `stages` to whatever your flow is.
        stages = [
            ("input", ACCENT_2),
            ("encode", ACCENT),
            ("decode", DETAIL),
            ("output", ACCENT_2),
        ]
        diagram = pipeline_diagram(stages, stage_width=1.7, gap=0.35)
        self.play(FadeIn(diagram, shift=UP * 0.1), run_time=0.8)

        caption = body_text(
            "edit `stages` in this file to describe your pipeline",
            size=18,
            color=MUTED,
        )
        caption.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(caption), run_time=0.4)
        self.wait(2.5)

        fade_out_all(self)
