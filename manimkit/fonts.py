"""Project-level font registration.

If the user drops TTF/OTF files in `<project>/assets/fonts/`, this module
scans the directory at scene-construct time and registers them with the
underlying pango layer so `Text(font="MyCustomFont", ...)` resolves.

Most agents won't need to touch this -- it's a no-op when the directory
doesn't exist. Call `register_fonts(project_dir)` from your scene
constructor before instantiating any `Text` that references a custom font.
"""
from __future__ import annotations

import os
from pathlib import Path


_REGISTERED: set[str] = set()


def register_fonts(project_dir: str | Path) -> list[str]:
    """Register every TTF/OTF under <project_dir>/assets/fonts/.

    Returns the absolute paths of newly registered fonts.
    """
    project_dir = Path(project_dir)
    fonts_dir = project_dir / "assets" / "fonts"
    if not fonts_dir.exists():
        return []

    newly_registered: list[str] = []
    for ext in (".ttf", ".otf", ".TTF", ".OTF"):
        for font_path in fonts_dir.glob(f"*{ext}"):
            key = str(font_path.resolve())
            if key in _REGISTERED:
                continue
            try:
                import manimpango  # type: ignore

                manimpango.register_font(key)
                _REGISTERED.add(key)
                newly_registered.append(key)
            except Exception:
                # Silently ignore if manimpango isn't available or the
                # font fails to load. The fallback font will be used.
                pass

    return newly_registered


def is_font_available(name: str) -> bool:
    """Return True if a font with this family name is known to pango."""
    try:
        import manimpango  # type: ignore

        return name in set(manimpango.list_fonts())
    except Exception:
        return False
