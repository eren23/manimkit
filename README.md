# manimkit

> An agent-friendly toolkit for producing [Manim](https://www.manim.community/) explainer videos.

`manimkit` is a thin layer on top of Manim that gives **LLM agents** (Claude, Codex, etc.) and humans:

- a **CLI** to scaffold projects and scenes (`manimkit new`, `manimkit scene`, `manimkit render`)
- two production-ready **themes** (dark + paper)
- a library of **primitives** — title cards, bar charts, pipeline diagrams, code blocks, callouts, sparse grids
- a **render pipeline** that produces individual scene mp4s and stitches them into a final video via ffmpeg
- a single, predictable project format (`project.json` + `scenes/*.py`) so agents can read and write projects without ambiguity

## Why?

Manim is wonderful but its blank-canvas API forces every project to re-invent the same things: a theme, a render script, a way to glue scenes together. Agents do this badly and repeatedly. `manimkit` ships those decisions pre-made.

## Install

```bash
pip install manimkit
# or, with the optional paper-texture baking dependency
pip install "manimkit[paper]"
```

You also need `ffmpeg` on PATH:

```bash
brew install ffmpeg          # macOS
sudo apt install ffmpeg      # Debian/Ubuntu
```

## Quickstart

```bash
manimkit new my_first_video
manimkit scene my_first_video method --template diagram
manimkit scene my_first_video results --template chart
manimkit render my_first_video
# final mp4: my_first_video/outputs/final_480p15.mp4
```

`manimkit new` scaffolds a directory like this:

```
my_first_video/
├── project.json
├── scenes/
│   └── scene01_intro.py
├── outputs/        (gitignored)
└── notes/
```

Open any scene file and you'll see imports from `manimkit.themes.dark` (colors + text helpers) and `manimkit.primitives.*` (shapes, charts, diagrams). Edit, then:

```bash
manimkit render my_first_video --quality -qh    # 1080p60 final
```

## Examples

Three runnable examples live in `examples/`:

| Example | What it shows |
|---|---|
| `01_hello_world`     | title + bullet-list body + outro |
| `02_bar_chart`       | data-driven bar chart with axes |
| `03_pipeline_diagram`| pipeline boxes + arrows + a callout |

Run any of them:

```bash
manimkit render examples/01_hello_world
```

## For agents

Read `docs/AGENTS.md`. It is the canonical convention guide for agents producing manimkit projects.

## Documentation

- [`docs/AGENTS.md`](docs/AGENTS.md) — conventions for AI agents (Claude, Codex, etc.)
- [`docs/PRIMITIVES.md`](docs/PRIMITIVES.md) — catalog of every primitive helper with code examples
- [`docs/PIPELINE.md`](docs/PIPELINE.md) — how render and stitch work end-to-end
- [`docs/THEMES.md`](docs/THEMES.md) — color palettes and theme-specific helpers

## License

MIT.
