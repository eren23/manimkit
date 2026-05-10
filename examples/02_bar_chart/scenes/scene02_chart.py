"""Scene 2 -- four-bar chart."""
from __future__ import annotations

from manim import DOWN, FadeIn, Scene, UP

from manimkit.themes.dark import (
    ACCENT,
    ACCENT_2,
    BG,
    DETAIL,
    DIFF,
    GOOD,
    MUTED,
    body_text,
    fade_out_all,
    title_text,
)
from manimkit.primitives.charts import bar_chart


class ChartScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        title = title_text("GSM8K accuracy", size=30, color=ACCENT)
        title.to_edge(UP, buff=0.4)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.5)

        labels = ["baseline", "fine-tune", "rag", "ensemble"]
        values = [0.34, 0.58, 0.71, 0.83]
        colors = [DIFF, ACCENT_2, ACCENT, GOOD]
        chart = bar_chart(values, labels, colors=colors, height=3.0)
        chart.move_to([0, -0.5, 0])
        self.play(FadeIn(chart), run_time=0.6)

        cap = body_text("higher is better", size=18, color=MUTED)
        cap.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.5)

        fade_out_all(self)
