# Primitives catalog

Every primitive is a **factory function** that returns a Manim mobject (typically a `VGroup`). You position it with `.move_to(...)` and animate it with `self.play(FadeIn(...))` or whatever animation you prefer. No primitive auto-adds to a scene.

## titles

```python
from manimkit.primitives.titles import title_card, section_header, outro

card = title_card("Hello", subtitle="optional sub", title_color=ACCENT)
hdr  = section_header("Section 2", color=ACCENT, size=32).to_edge(UP, buff=0.4)
end  = outro("the end", color=GOOD, size=36)
```

## text

```python
from manimkit.primitives.text import text, title, caption, paragraph

p = paragraph(["first line", "second line", "third line"], size=20, color=FG)
```

## shapes

```python
from manimkit.primitives.shapes import pill, panel, patch_grid, sparse_grid

label = pill("INPUT", color=ACCENT, width=2.4, height=0.6)
bg    = panel(width=9.0, height=1.5, color=MUTED, fill_opacity=0.05)
grid  = patch_grid(rows=4, cols=8, color=ACCENT, cell=0.22)
sae   = sparse_grid(rows=16, cols=16, color_off=MUTED, color_on=ACCENT,
                    lit_cells=[5, 23, 88, 110], cell=0.15)
```

## arrows

```python
from manimkit.primitives.arrows import arrow_between, arrow_vertical, dashed_arrow, leader_line

a = arrow_between(left_box, right_box, color=MUTED)
v = arrow_vertical(bottom_box, top_box, color=GOOD)
d = dashed_arrow(start_point, end_mob, color=DETAIL)
ll = leader_line(target_xy, callout_block, color=DETAIL)
```

## charts

```python
from manimkit.primitives.charts import bar_chart, grouped_bars, complexity_bar, axes_2d

chart = bar_chart(values=[0.3, 0.6, 0.8], labels=["A", "B", "C"],
                  colors=[ACCENT_2, ACCENT, GOOD], height=3.0)

groups = grouped_bars(
    value_groups=[(0.42, 0.28, 0.18), (0.55, 0.41, 0.25)],
    labels=["author1", "author2"],
    series_colors=[MUTED, DIFF, ACCENT],
)

cost = complexity_bar("O(N^2)", length_units=5.0, color=WARN)
```

`bar_chart` animates well with `FadeIn(chart)` or `GrowFromEdge(chart, DOWN)`.

## diagrams

```python
from manimkit.primitives.diagrams import pipeline_diagram, two_column_split, three_column_cards, flow_box

stages = [("input", ACCENT_2), ("encode", ENCODER), ("decode", DETAIL)]
flow = pipeline_diagram(stages, stage_width=1.8, gap=0.45)

cards = three_column_cards([
    ("Card A", "first body line", ACCENT),
    ("Card B", "second body line", ACCENT_2),
    ("Card C", "third body line", DETAIL),
])
```

## code

```python
from manimkit.primitives.code import code_block, inline_code

block = code_block(
    ["def attention(Q, K, V):",
     "    scores = Q @ K.T",
     "    return softmax(scores) @ V"],
    highlight_lines=[1],   # zero-indexed
)
ic = inline_code("torch.nn.Linear", color=ACCENT_2)
```

## math

```python
from manimkit.primitives.math import matrix_mob, equation, transform_equation, indicate_term, labeled_arrow_for_term

A = matrix_mob([["a", "b"], ["c", "d"]])
eq = equation(r"y = W x + b", size=40)

eq2 = equation(r"y = \sigma(W x + b)", size=40)
transform_equation(self, eq, eq2)        # morphs eq -> eq2

indicate_term(self, eq2, indices=[3, 4], color=ACCENT)  # blink chosen tokens
```

## grids

```python
from manimkit.primitives.grids import dense_bar_stripe, dense_column

stripe = dense_bar_stripe(n=64, color=DIFF, total_width=5.0, height_max=1.4)
col    = dense_column(n=24, color=ACCENT, height_total=4.0)
```

## callouts

```python
from manimkit.primitives.callouts import callout, annotated_callout

co = callout("feature 1098", desc="@hug decorator", color=DETAIL)

ac = annotated_callout(
    target_point=target_cell.get_right(),
    title="this one",
    desc="explained here",
    offset=(2.0, 1.0),
    color=DETAIL,
)
self.play(FadeIn(ac))
```

## transitions

```python
from manimkit.primitives.transitions import fade_out_all, scene_break, fade_in_lagged

fade_in_lagged(self, [row1, row2, row3], lag_ratio=0.20)
scene_break(self, hold=0.5, run_time=0.6)
fade_out_all(self)
```
