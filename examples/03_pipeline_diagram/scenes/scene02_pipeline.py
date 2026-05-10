"""Scene 2 -- the pipeline diagram itself."""
from __future__ import annotations

from manim import DOWN, FadeIn, Scene, UP

from manimkit.themes.dark import (
    ACCENT,
    ACCENT_2,
    BG,
    DETAIL,
    ENCODER,
    MUTED,
    body_text,
    fade_out_all,
    title_text,
)
from manimkit.primitives.diagrams import pipeline_diagram


class PipelineScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        title = title_text("Pipeline", size=30, color=ACCENT)
        title.to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.5)

        stages = [
            ("input", ACCENT_2),
            ("encoder", ENCODER),
            ("transform", DETAIL),
            ("output", ACCENT_2),
        ]
        diagram = pipeline_diagram(stages, stage_width=1.8, gap=0.45)
        diagram.move_to([0, 0, 0])
        self.play(FadeIn(diagram, shift=UP * 0.15), run_time=0.8)

        cap = body_text("arrows are auto-generated between adjacent stages",
                        size=18, color=MUTED)
        cap.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.5)

        fade_out_all(self)
