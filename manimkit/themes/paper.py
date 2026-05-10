"""Paper theme. Cream background, ink foreground.

Optimized for "handwritten notebook" or "academic paper" feels. No external
SVG dependencies: ink-style text rendered with `Write` looks like a fountain
pen if you keep `run_time` slow.

If you want a textured paper background (noise + ruled lines), call
`manimkit.scaffolding.bake_texture.bake_cream_lined()` once and point
`paper_background(image_path=...)` at the resulting PNG.

Standard usage:

    from manim import Scene
    from manimkit.themes.paper import (
        PAPER_BG, INK, hand_text, set_paper_background,
    )

    class MyPaperScene(Scene):
        def construct(self):
            set_paper_background(self)
            title = hand_text("A page from the notebook", size=32)
            self.play(self.add_drawing(title))
"""
from __future__ import annotations

from pathlib import Path

from manim import (
    BLACK,
    BOLD,
    DOWN,
    ImageMobject,
    LEFT,
    NORMAL,
    Rectangle,
    RIGHT,
    Scene,
    Text,
    UP,
    Write,
)

# ---------- Color palette ---------------------------------------------------
PAPER_BG = "#F1E8D2"    # warm cream
PAPER_BG_COOL = "#EDE9DA"  # cooler off-white variant
INK = "#1A2C4F"         # navy ink
INK_LIGHT = "#3D4D6E"   # lighter ink for subscripts / annotations
RED_INK = "#9B1B1B"     # red pen
PENCIL = "#5C5C5C"      # graphite
RULE = "#C8B89A"        # faint horizontal rule color
MARGIN = "#C25B5B"      # red margin line

# Default handwritten-feel font preferences. Falls back to whatever is
# installed; tools/font_register can load TTFs from a project's assets/fonts.
HAND_FONT_CANDIDATES = [
    "Caveat",
    "Patrick Hand",
    "Kalam",
    "Bradley Hand",
    "Comic Sans MS",  # ultimate fallback
]


def _hand_font_default() -> str:
    """Pick the first candidate that's plausibly available. Manim/manimpango
    silently falls back if the font is missing, so a best-effort string is
    safe."""
    # We don't probe the system here; pango will substitute if needed.
    return HAND_FONT_CANDIDATES[0]


# ---------- Text helpers ----------------------------------------------------
def hand_text(text: str, size: int = 28, color: str = INK,
              weight: str = NORMAL, font: str | None = None) -> Text:
    """Handwritten-feel text. Uses the first available hand font."""
    return Text(
        text,
        font=font or _hand_font_default(),
        font_size=size,
        color=color,
        weight=weight,
    )


def margin_text(text: str, size: int = 20, color: str = MARGIN,
                weight: str = BOLD) -> Text:
    """Red-margin annotation text (reading-marker style)."""
    return hand_text(text, size=size, color=color, weight=weight)


# ---------- Background helpers ----------------------------------------------
def set_paper_background(scene: Scene, image_path: str | None = None) -> None:
    """Set up a cream paper background. Pass a baked texture PNG via
    `image_path` for ruled / textured paper; otherwise renders a flat fill."""
    if image_path and Path(image_path).exists():
        bg = ImageMobject(image_path)
        bg.scale_to_fit_height(scene.camera.frame_height)
        bg.scale_to_fit_width(scene.camera.frame_width)
        scene.add(bg)
    else:
        scene.camera.background_color = PAPER_BG


def margin_line(scene: Scene, x: float = -5.5, color: str = MARGIN) -> Rectangle:
    """Draw a vertical red margin line down the page."""
    line = Rectangle(
        width=0.04,
        height=scene.camera.frame_height,
        stroke_width=0,
        fill_color=color,
        fill_opacity=0.9,
    )
    line.move_to([x, 0, 0])
    return line


def ruled_lines(scene: Scene, n: int = 12, color: str = RULE,
                opacity: float = 0.5) -> list[Rectangle]:
    """Return horizontal ruled lines spaced evenly down the visible frame."""
    h = scene.camera.frame_height
    w = scene.camera.frame_width
    step = h / (n + 1)
    lines: list[Rectangle] = []
    for i in range(1, n + 1):
        y = h / 2 - i * step
        ln = Rectangle(
            width=w,
            height=0.02,
            stroke_width=0,
            fill_color=color,
            fill_opacity=opacity,
        )
        ln.move_to([0, y, 0])
        lines.append(ln)
    return lines


def ink_write(scene: Scene, mobject, run_time: float = 1.6) -> None:
    """Play a slow Write so strokes feel like a fountain pen, not a printer."""
    scene.play(Write(mobject, run_time=run_time))
