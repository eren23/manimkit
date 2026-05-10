"""__SCENE_TITLE__ -- callout-with-leader-line example."""
from __future__ import annotations

from manim import DOWN, FadeIn, Scene, Square, UP

from manimkit.themes.__THEME__ import (
    ACCENT,
    BG,
    DETAIL,
    MUTED,
    body_text,
    fade_out_all,
    title_text,
)
from manimkit.primitives.callouts import annotated_callout


class __SCENE_CLASS__(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        title = title_text("__SCENE_TITLE__", size=30, color=ACCENT)
        title.to_edge(UP, buff=0.5)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.5)

        # The thing being labeled. Replace with whatever your subject is.
        target = Square(side_length=1.2, color=ACCENT, fill_opacity=0.3)
        target.move_to([-2.0, -0.5, 0])
        self.play(FadeIn(target), run_time=0.4)

        # Callout: a title + optional description, with a leader line to the
        # target's center, offset toward the upper right.
        co = annotated_callout(
            target_point=target.get_right(),
            title="this is a square",
            desc="callouts have a leader line",
            offset=(2.6, 0.8),
            color=DETAIL,
        )
        self.play(FadeIn(co), run_time=0.6)
        self.wait(2.5)

        fade_out_all(self)
