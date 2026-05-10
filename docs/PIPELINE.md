# Pipeline

How `manimkit render` works end-to-end.

## The flow

1. The CLI locates the project directory (`find_project`) under the current root (defaults to the CWD).
2. It reads `project.json` and parses it into a `Project` dataclass (`pipeline.project.Project`).
3. For each entry in `project.scene_order`, it shells out:
   ```
   python -m manim render \
       --media_dir <project>/media \
       <project>/<scene.file> \
       <scene.class> \
       <quality> \
       --format mp4
   ```
   Each scene's mp4 is written to `<project>/media/videos/<scene_stem>/<resolution>/<ClassName>.mp4`.
4. Once all scenes are rendered, `stitch_outputs` writes a manifest:
   ```
   # <project>/outputs/concat_<resolution>.txt
   file '/abs/path/to/scene1.mp4'
   file '/abs/path/to/scene2.mp4'
   ...
   ```
   and runs:
   ```
   ffmpeg -y -f concat -safe 0 -i concat_<resolution>.txt \
          -c copy <project>/outputs/final_<resolution>.mp4
   ```
   `-c copy` skips re-encoding; this is fast and lossless **iff** every scene mp4 has the same codec, resolution, and framerate, which they do when rendered at the same quality flag.

## Quality flags

| Flag  | Resolution | Framerate | Typical use         |
|-------|------------|-----------|---------------------|
| `-ql` | 480p       | 15 fps    | draft iteration     |
| `-qm` | 720p       | 30 fps    | preview / social    |
| `-qh` | 1080p      | 60 fps    | final               |
| `-qk` | 2160p (4K) | 60 fps    | for screens / print |

The CLI also accepts aliases: `low`/`medium`/`high`/`4k`, the resolution string itself (`1080p60`), or the bare letter (`l`/`m`/`h`/`k`).

## Render a single scene

```bash
manimkit render my_project scene01_intro
# or by class name:
manimkit render my_project IntroScene
```

This skips stitching. Useful for fast iteration on one scene at a time.

## Render with a quality override

```bash
manimkit render my_project --quality=-qh
manimkit render my_project --quality high
manimkit render my_project --quality 1080p60
```

The override does not modify `project.json`. To change a project's default quality, edit the `quality` field there.

## Directory output

After a successful `manimkit render`:

```
my_project/
├── project.json
├── scenes/...
├── media/                                  # per-scene renders (gitignored)
│   └── videos/
│       └── scene01_intro/480p15/IntroScene.mp4
└── outputs/                                # stitched finals (gitignored)
    ├── concat_480p15.txt
    └── final_480p15.mp4
```

## Programmatic use

The Python API mirrors the CLI:

```python
from manimkit.pipeline import load_project, render_scene, stitch_outputs

project = load_project("my_project")
for scene in project.scene_order:
    render_scene(project.project_dir, scene, quality="-qh")
final = stitch_outputs(project, quality="-qh")
print(f"final at {final}")
```
