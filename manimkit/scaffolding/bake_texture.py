"""Bake a cream-lined paper background PNG.

Use once per project; the resulting PNG is referenced by
`manimkit.themes.paper.set_paper_background(image_path=...)`.

Requires Pillow. Install via `pip install manimkit[paper]`.
"""
from __future__ import annotations

from pathlib import Path


def bake_cream_lined(output_path: str | Path, width: int = 1920,
                     height: int = 1080, base_color: tuple[int, int, int] = (241, 232, 210),
                     rule_color: tuple[int, int, int] = (200, 184, 154),
                     n_rules: int = 22,
                     margin_color: tuple[int, int, int] = (194, 91, 91),
                     noise_strength: int = 10,
                     vignette_strength: float = 0.30) -> Path:
    """Generate a cream-lined paper texture and save as PNG.

    Args:
        output_path: where to save the PNG.
        base_color: RGB tuple for the paper base.
        rule_color: RGB for horizontal rules.
        n_rules: number of horizontal rules.
        margin_color: RGB for the vertical red margin line.
        noise_strength: 0..40, higher = more grain.
        vignette_strength: 0..1, edge darkening.
    """
    try:
        from PIL import Image, ImageDraw, ImageFilter
        import numpy as np
    except ImportError as e:
        raise ImportError(
            "bake_cream_lined requires Pillow + numpy. "
            "Install via `pip install manimkit[paper]`."
        ) from e

    img = Image.new("RGB", (width, height), color=base_color)
    arr = np.array(img, dtype=np.int16)

    # Add per-pixel noise so paper looks textured rather than flat.
    rng = np.random.default_rng(seed=42)
    noise = rng.integers(-noise_strength, noise_strength, size=arr.shape, dtype=np.int16)
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr)

    # Faint horizontal rules
    draw = ImageDraw.Draw(img)
    rule_spacing = height // (n_rules + 1)
    for i in range(1, n_rules + 1):
        y = i * rule_spacing
        draw.line([(0, y), (width, y)], fill=rule_color, width=1)

    # Red margin line
    margin_x = int(width * 0.08)
    draw.line([(margin_x, 0), (margin_x, height)], fill=margin_color, width=2)

    # Vignette (darken edges)
    if vignette_strength > 0:
        v = np.zeros((height, width), dtype=np.float32)
        cx, cy = width / 2, height / 2
        max_d = (cx ** 2 + cy ** 2) ** 0.5
        ys, xs = np.indices((height, width))
        d = ((xs - cx) ** 2 + (ys - cy) ** 2) ** 0.5
        v = (d / max_d) ** 2 * vignette_strength
        arr = np.array(img, dtype=np.float32)
        for c in range(3):
            arr[..., c] = arr[..., c] * (1 - v)
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    img = img.filter(ImageFilter.GaussianBlur(radius=0.6))
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path, "PNG", optimize=True)
    return output_path
