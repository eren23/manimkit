"""Scene transitions.

The `fade_out_all` helper is the most-used: call it as the last line of every
scene so the next one starts clean. `scene_break` is a more theatrical pause.
"""
from __future__ import annotations

from manim import FadeOut, Scene


def fade_out_all(scene: Scene, run_time: float = 0.7) -> None:
    """Fade every active mobject. End every scene with this."""
    if scene.mobjects:
        scene.play(*[FadeOut(m) for m in list(scene.mobjects)], run_time=run_time)


def scene_break(scene: Scene, hold: float = 0.5, run_time: float = 0.6) -> None:
    """A dramatic pause + fade. Use sparingly between major sections."""
    scene.wait(hold)
    fade_out_all(scene, run_time=run_time)


def fade_in_lagged(scene: Scene, mobjects, lag_ratio: float = 0.10,
                   run_time: float = 1.0, shift_y: float = 0.08) -> None:
    """Animate a list of mobjects with a slight stagger. Use for bullet
    lists or table rows."""
    from manim import FadeIn, LaggedStart, UP

    scene.play(
        LaggedStart(
            *[FadeIn(m, shift=UP * shift_y) for m in mobjects],
            lag_ratio=lag_ratio,
        ),
        run_time=run_time,
    )
