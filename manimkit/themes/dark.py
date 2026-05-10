"""Dark theme. LCD-on-glass palette.

Designed to look good at 480p preview and 1080p+ final renders. All colors
are hex strings so they can be passed directly to Manim mobjects, used in
matplotlib for asset baking, or written into project metadata.

Standard usage:

    from manim import Scene, FadeIn
    from manimkit.themes.dark import BG, ACCENT, title_text, fade_out_all

    class MyScene(Scene):
        def construct(self):
            self.camera.background_color = BG
            t = title_text("Hello", color=ACCENT)
            self.play(FadeIn(t))
            self.wait(1)
            fade_out_all(self)
"""
from __future__ import annotations

from manim import BOLD, NORMAL, FadeOut, Scene, Text

# ---------- Color palette ---------------------------------------------------
# Background + foreground
BG = "#0D1117"          # near-black, slight blue
FG = "#F5F7FA"          # near-white
MUTED = "#94A3B8"       # slate-400, captions and grid lines

# Accent family (cool / warm pairs)
ACCENT = "#22D3EE"      # cyan-400, primary accent
ACCENT_2 = "#A3E635"    # lime-400, secondary accent
ACCENT_WARM = "#FB923C" # orange-400, contrast accent

# Semantic colors
GOOD = "#34D399"        # emerald-400, positive / validated
WARN = "#FB7185"        # rose-400, negative / warning
DETAIL = "#C084FC"      # purple-400, emphasis / annotation
DIFF = "#60A5FA"        # blue-400, neutral data / diffs
ENCODER = "#F59E0B"     # amber-500, encoder-like blocks
ALIGN = "#F472B6"       # pink-400, alignment / matching

# Convenience grouping for agents that want to cycle through 5-6 colors
PALETTE = [ACCENT, ACCENT_2, DETAIL, DIFF, GOOD, ENCODER]

# Default font; override per scene if installed font set differs.
FONT = "Avenir"


# ---------- Text helpers ----------------------------------------------------
def title_text(text: str, size: int = 34, color: str = FG, weight: str = BOLD,
               font: str = FONT) -> Text:
    """Title-weight text in theme typeface."""
    return Text(text, font=font, font_size=size, color=color, weight=weight)


def body_text(text: str, size: int = 24, color: str = FG, weight: str = NORMAL,
              font: str = FONT) -> Text:
    """Body-weight text in theme typeface."""
    return Text(text, font=font, font_size=size, color=color, weight=weight)


def caption_text(text: str, size: int = 16, color: str = MUTED,
                 weight: str = NORMAL, font: str = FONT) -> Text:
    """Smaller muted text for captions / annotations."""
    return Text(text, font=font, font_size=size, color=color, weight=weight)


# ---------- Scene helpers ---------------------------------------------------
def fade_out_all(scene: Scene, run_time: float = 0.7) -> None:
    """Fade every active mobject. Use at the end of every scene so the next
    scene starts on a clean stage."""
    if scene.mobjects:
        scene.play(*[FadeOut(m) for m in list(scene.mobjects)], run_time=run_time)


def set_dark_background(scene: Scene) -> None:
    """Set the scene's camera background to the theme's BG color."""
    scene.camera.background_color = BG
