# AGENTS.md — conventions for AI agents using manimkit

> This file is the **single source of truth** for how an AI agent should author manimkit projects. Read this first.

## TL;DR

A manimkit project is a directory with:
- `project.json` — metadata + ordered scene list
- `scenes/*.py` — one Manim `Scene` per file
- `outputs/` and `media/` — gitignored

You scaffold projects via the CLI, then **edit the scene `.py` files directly**. Do not invent your own folder layout, your own render script, or your own theme — `manimkit` already provides those. Reuse them.

## The golden path

1. **Scaffold**:
   ```bash
   manimkit new my_project [--theme dark|paper] [--quality -ql|-qh|...]
   manimkit scene my_project intro    --template title
   manimkit scene my_project method   --template diagram
   manimkit scene my_project results  --template chart
   manimkit scene my_project outro    --template title
   ```
2. **Edit each `scenes/sceneNN_*.py`** to put your actual content inside `construct(self)`.
3. **Render**:
   ```bash
   manimkit render my_project --quality -qh
   ```
4. The final mp4 lands at `my_project/outputs/final_<resolution>.mp4`.

## Project file format

`project.json` is the contract:

```json
{
  "project_id": "my_project",
  "title": "Display Title",
  "subtitle": "Optional one-line subtitle",
  "theme": "dark",
  "quality": "-ql",
  "tags": ["whatever"],
  "scene_order": [
    {"file": "scenes/scene01_intro.py",  "class": "IntroScene",  "title": "Intro"},
    {"file": "scenes/scene02_method.py", "class": "MethodScene", "title": "Method"}
  ]
}
```

**`scene_order` is authoritative.** The render pipeline iterates it in order, renders each scene, and ffmpeg-concats the mp4s. Scenes not listed are not rendered. Reorder by editing the array.

## Scene file conventions

Every scene file:
1. Imports theme constants and helpers from `manimkit.themes.<theme>`.
2. Imports primitives it actually uses from `manimkit.primitives.*`.
3. Defines exactly one `class XxxScene(Scene)`.
4. Sets `self.camera.background_color = BG` at the top of `construct`.
5. Ends `construct` with `fade_out_all(self)` so the next scene starts clean.

Minimal example:

```python
from manim import FadeIn, Scene, UP
from manimkit.themes.dark import ACCENT, BG, fade_out_all, title_text


class HelloScene(Scene):
    def construct(self) -> None:
        self.camera.background_color = BG
        t = title_text("Hello", size=36, color=ACCENT)
        self.play(FadeIn(t, shift=UP * 0.2))
        self.wait(2.0)
        fade_out_all(self)
```

## What to import — the cheat sheet

```python
# Theme constants (pick your theme module):
from manimkit.themes.dark import (
    BG, FG, MUTED,
    ACCENT, ACCENT_2, ACCENT_WARM,
    GOOD, WARN, DETAIL, DIFF, ENCODER, ALIGN,
    PALETTE,
    title_text, body_text, caption_text,
    fade_out_all, set_dark_background,
)
# or for cream / ink paper feel:
from manimkit.themes.paper import (
    PAPER_BG, INK, INK_LIGHT, RED_INK, PENCIL, RULE, MARGIN,
    hand_text, margin_text,
    set_paper_background, margin_line, ruled_lines, ink_write,
)

# Primitives (import only what you need):
from manimkit.primitives.titles      import title_card, section_header, outro
from manimkit.primitives.text        import paragraph
from manimkit.primitives.shapes      import pill, panel, patch_grid, sparse_grid
from manimkit.primitives.arrows      import arrow_between, arrow_vertical, dashed_arrow, leader_line
from manimkit.primitives.charts      import bar_chart, grouped_bars, complexity_bar, axes_2d
from manimkit.primitives.diagrams    import pipeline_diagram, two_column_split, three_column_cards, flow_box
from manimkit.primitives.code        import code_block, inline_code
from manimkit.primitives.math        import matrix_mob, equation, transform_equation, indicate_term
from manimkit.primitives.grids       import dense_bar_stripe, dense_column
from manimkit.primitives.callouts    import callout, annotated_callout
from manimkit.primitives.transitions import fade_out_all, scene_break, fade_in_lagged
```

## When you (agent) do not know what helper to use

1. Look first at `manimkit/primitives/<area>.py` — every helper has a one-paragraph docstring.
2. The `examples/` directory contains three full working projects. Match your situation to the closest example and copy that pattern.
3. If no primitive fits, fall back to plain Manim mobjects (`RoundedRectangle`, `Text`, `Arrow`, etc.). Don't invent a new "common/" module — keep helpers in your scene file.

## Common pitfalls

- **Render quality flag**: pass it as `--quality=-ql` to the CLI (the `=` matters if you'd otherwise hit argparse's prefix-matching). The CLI also accepts `--quality low` / `--quality 480p15`.
- **Off-frame content**: Manim's default frame is 14×8 units (-7..+7 horizontally, -4..+4 vertically). Anchor text and shapes within those bounds.
- **Overlapping text**: when laying out many rows or columns, leave at least 0.15 units of vertical gap between content blocks. The eye is forgiving but `next_to(buff=...)` is not.
- **Stitch failures**: every scene mp4 must be at the same resolution for ffmpeg's `-c copy` concat to work. The render pipeline does this automatically if you only render at one quality.
- **`Code` mobject**: avoid it; the bundled `code_block` primitive renders code as `Text` for portability and visual consistency.

## When the user asks you to "make a video about X"

1. Decompose into 5–9 scenes following the **WHY → WHAT → HOW → RESULTS → SO WHAT** arc (or whichever narrative shape fits).
2. Pick a theme: `dark` for a tech / research feel; `paper` for an academic / notebook feel.
3. Scaffold the project with the right template per scene:
   - Opening + closing scenes → `--template title`
   - Method-explanation scenes → `--template diagram` or `--template code`
   - Results scenes → `--template chart`
   - Pure-text "claim" scenes → `--template blank`
4. Fill in each scene's `construct()` with concrete content. Hardcode data as Python lists; do not load from external files unless the user asks.
5. Run `manimkit render <project> --quality=-ql` to draft. Iterate. Re-render with `--quality=-qh` for the final.
6. Each scene should hold its final beat for at least 2.5 seconds (`self.wait(2.5)`) so viewers can read.

## What NOT to do

- Don't create your own `theme.py` in the project. Use `manimkit.themes.*`.
- Don't shell out to `manim` directly. Use the CLI's render command.
- Don't write a custom ffmpeg concat command. Use the CLI's stitch.
- Don't put raw file paths to external assets without checking they exist — the renderer will fail mid-stream.
- Don't import private (`_`-prefixed) helpers. They will change without notice.

## How to extend

If you need a primitive that doesn't exist (e.g. a Venn diagram, a token-by-token streaming animation), define it as a local helper in your scene file. If three or more of your scenes need the same helper, that's a signal to upstream it; open a PR.
