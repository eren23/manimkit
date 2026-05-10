"""Theme modules. Each theme module exports color constants and theme-specific
helper factories (e.g. text in the theme's primary color).

Available themes:
- `manimkit.themes.dark`: LCD-on-glass dark mode (default).
- `manimkit.themes.paper`: cream + ink paper feel.
"""
from manimkit.themes import dark, paper  # noqa: F401

__all__ = ["dark", "paper"]
