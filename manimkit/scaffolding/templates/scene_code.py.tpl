"""__SCENE_TITLE__ -- code block example."""
from __future__ import annotations

from manim import DOWN, FadeIn, Scene, UP

from manimkit.themes.__THEME__ import (
    ACCENT,
    BG,
    MUTED,
    body_text,
    fade_out_all,
    title_text,
)
from manimkit.primitives.code import code_block


class __SCENE_CLASS__(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG

        title = title_text("__SCENE_TITLE__", size=30, color=ACCENT)
        title.to_edge(UP, buff=0.5)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.5)

        # Replace these lines with your own code.
        snippet = [
            "def attention(Q, K, V):",
            "    scores = Q @ K.T",
            "    attn = softmax(scores)",
            "    return attn @ V",
        ]
        block = code_block(snippet, highlight_lines=[2])  # highlight one line
        block.move_to([0, -0.3, 0])
        self.play(FadeIn(block), run_time=0.7)

        caption = body_text("edit `snippet` in this file with your code",
                            size=18, color=MUTED)
        caption.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(caption), run_time=0.4)
        self.wait(2.5)

        fade_out_all(self)
