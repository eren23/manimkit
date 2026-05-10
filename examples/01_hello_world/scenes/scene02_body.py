"""Scene 2 -- the body: a 3-bullet list, fading in one by one."""
from __future__ import annotations

from manim import DOWN, FadeIn, LaggedStart, LEFT, Scene, UP

from manimkit.themes.dark import (
    ACCENT,
    BG,
    FG,
    GOOD,
    MUTED,
    body_text,
    caption_text,
    fade_out_all,
    title_text,
)


class BodyScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        title = title_text("What manimkit gives you", size=32, color=ACCENT)
        title.to_edge(UP, buff=0.5)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.5)

        bullets = [
            body_text("• Themes:  dark + paper",  size=24, color=FG),
            body_text("• Primitives:  titles, charts, diagrams, code, callouts",
                      size=24, color=FG),
            body_text("• Pipeline:  render + stitch via `manimkit render`",
                      size=24, color=FG),
        ]
        for i, b in enumerate(bullets):
            if i == 0:
                b.move_to([0, 0.7, 0])
            else:
                b.next_to(bullets[i - 1], DOWN, buff=0.35).align_to(bullets[0], LEFT)

        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.10) for b in bullets],
                              lag_ratio=0.35),
                  run_time=2.0)

        sub = caption_text("agents fill in scene files, manimkit handles the rest",
                           size=18, color=MUTED)
        sub.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(sub), run_time=0.4)
        self.wait(2.5)

        fade_out_all(self)
