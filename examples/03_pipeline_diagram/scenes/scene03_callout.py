"""Scene 3 -- callout pointing at a single stage."""
from __future__ import annotations

from manim import FadeIn, Scene, UP

from manimkit.themes.dark import (
    ACCENT,
    ACCENT_2,
    BG,
    DETAIL,
    ENCODER,
    fade_out_all,
    title_text,
)
from manimkit.primitives.callouts import annotated_callout
from manimkit.primitives.diagrams import pipeline_diagram


class CalloutScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        title = title_text("Annotating one stage", size=30, color=ACCENT)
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
        self.play(FadeIn(diagram, shift=UP * 0.15), run_time=0.6)

        # Build a callout pointing at the encoder stage.
        encoder_box = diagram[0][1]  # first row child = encoder VGroup
        # Note: `pipeline_diagram` returns VGroup(row, *arrows); row[0] is the
        # first stage box. To target encoder (the 2nd stage), reach row[1].
        encoder_box = diagram[0][1]  # row[1] = encoder

        co = annotated_callout(
            target_point=encoder_box.get_top(),
            title="encoder",
            desc="maps input -> latent",
            offset=(-1.5, 1.8),
            color=ENCODER,
        )
        self.play(FadeIn(co), run_time=0.6)
        self.wait(2.5)

        fade_out_all(self)
