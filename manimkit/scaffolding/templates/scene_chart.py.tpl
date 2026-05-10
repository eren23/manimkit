"""__SCENE_TITLE__ -- bar chart example."""
from __future__ import annotations

from manim import DOWN, FadeIn, GrowFromEdge, LaggedStart, Scene, UP

from manimkit.themes.__THEME__ import (
    ACCENT,
    ACCENT_2,
    BG,
    DETAIL,
    GOOD,
    MUTED,
    body_text,
    fade_out_all,
    title_text,
)
from manimkit.primitives.charts import bar_chart


class __SCENE_CLASS__(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        title = title_text("__SCENE_TITLE__", size=30, color=ACCENT)
        title.to_edge(UP, buff=0.5)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.5)

        # Edit these arrays with your own data.
        labels = ["A", "B", "C", "D"]
        values = [0.32, 0.55, 0.74, 0.81]
        colors = [ACCENT_2, ACCENT, DETAIL, GOOD]

        chart = bar_chart(values, labels, colors=colors, height=3.2)
        chart.move_to([0, -0.5, 0])
        self.play(FadeIn(chart), run_time=0.6)

        caption = body_text("replace `labels` and `values` with your data",
                            size=18, color=MUTED)
        caption.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(caption), run_time=0.4)
        self.wait(2.5)

        fade_out_all(self)
