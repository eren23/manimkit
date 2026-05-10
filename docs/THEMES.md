# Themes

Two themes ship out of the box. Choose one per project via `project.json`'s `theme` field; the scaffolding CLI also writes the right theme imports into the first scene.

## Dark (`manimkit.themes.dark`)

Background `#0D1117`, foreground `#F5F7FA`. Cool primary accent (cyan), warm secondary (orange/amber). Designed to feel like an LCD-on-glass research render — clean for technical material, holds up at 1080p and 4K.

### Palette

| Constant      | Hex       | Role                       |
|---------------|-----------|----------------------------|
| `BG`          | `#0D1117` | background                 |
| `FG`          | `#F5F7FA` | foreground / titles        |
| `MUTED`       | `#94A3B8` | captions, secondary text   |
| `ACCENT`      | `#22D3EE` | primary accent (cyan)      |
| `ACCENT_2`    | `#A3E635` | secondary accent (lime)    |
| `ACCENT_WARM` | `#FB923C` | contrast accent (orange)   |
| `GOOD`        | `#34D399` | positive / validated       |
| `WARN`        | `#FB7185` | negative / warning         |
| `DETAIL`      | `#C084FC` | emphasis / annotation      |
| `DIFF`        | `#60A5FA` | neutral data / diffs       |
| `ENCODER`     | `#F59E0B` | encoder-like blocks        |
| `ALIGN`       | `#F472B6` | alignment / matching       |
| `PALETTE`     | list      | 6-color rotation           |

### Helpers

| Function                | Purpose                                  |
|-------------------------|------------------------------------------|
| `title_text(...)`       | bold title text in theme typeface        |
| `body_text(...)`        | normal-weight body text                  |
| `caption_text(...)`     | small muted captions                     |
| `set_dark_background()` | one-liner camera background set          |
| `fade_out_all(scene)`   | fade every active mobject (use at end)   |

## Paper (`manimkit.themes.paper`)

Cream background `#F1E8D2`, navy ink `#1A2C4F`. Tries to feel like a notebook page. No SVG dependencies — pure `Text` with handwritten-feel font candidates (Caveat, Patrick Hand, Bradley Hand) that pango falls back through automatically.

For textured paper (noise + ruled lines + vignette), bake a PNG once:

```bash
manimkit bake-texture assets/paper/cream_lined.png --width 1920 --height 1080
```

Then in your scene:

```python
from manimkit.themes.paper import set_paper_background

class MyScene(Scene):
    def construct(self):
        set_paper_background(self, image_path="assets/paper/cream_lined.png")
```

### Palette

| Constant         | Hex       | Role               |
|------------------|-----------|--------------------|
| `PAPER_BG`       | `#F1E8D2` | warm cream         |
| `PAPER_BG_COOL`  | `#EDE9DA` | cooler off-white   |
| `INK`            | `#1A2C4F` | navy ink           |
| `INK_LIGHT`      | `#3D4D6E` | annotation ink     |
| `RED_INK`        | `#9B1B1B` | red pen            |
| `PENCIL`         | `#5C5C5C` | graphite           |
| `RULE`           | `#C8B89A` | ruled lines        |
| `MARGIN`         | `#C25B5B` | red margin line    |

### Helpers

| Function                    | Purpose                                          |
|-----------------------------|--------------------------------------------------|
| `hand_text(...)`            | handwritten-feel text in ink                     |
| `margin_text(...)`          | red-pen margin annotation                        |
| `set_paper_background()`    | cream fill or baked texture image                |
| `margin_line(scene, x)`     | vertical red margin line                         |
| `ruled_lines(scene, n)`     | horizontal ruled lines list                      |
| `ink_write(scene, mob)`     | slow `Write` to feel like a fountain pen         |

## Custom fonts

Drop TTF/OTF files in `<project>/assets/fonts/`. Call `manimkit.fonts.register_fonts(project_dir)` from the top of your scene's `construct` before instantiating any `Text` that references a custom font family. If pango is missing, it silently no-ops and the default font is used.
