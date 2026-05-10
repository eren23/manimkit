"""manimkit CLI -- `manimkit <command> ...`.

Commands:
    new <name>              create a fresh project
    scene <project> <slug>  add a new scene to a project
    render <project>        render all scenes + stitch into a final mp4
    render <project> <scene>  render one scene only (no stitch)
    list <project>          print the scene_order of a project
    bake-texture <out>      bake a cream-lined paper background PNG

Examples:
    manimkit new my_explainer
    manimkit new my_paper_notes --theme paper
    manimkit scene my_explainer intuition --template diagram
    manimkit render my_explainer --quality -qh
    manimkit list my_explainer
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from manimkit import __version__
from manimkit.pipeline.project import Project, find_project, load_project
from manimkit.pipeline.quality import QUALITY_TO_RESOLUTION, resolve_quality
from manimkit.pipeline.render import ensure_manim_available, render_scene
from manimkit.pipeline.stitch import stitch_outputs
from manimkit.scaffolding.new_project import new_project as scaffold_new_project
from manimkit.scaffolding.new_scene import SCENE_TEMPLATES, new_scene as scaffold_new_scene


# ---------- subcommand handlers ---------------------------------------------

def cmd_new(args: argparse.Namespace) -> int:
    try:
        project_dir = scaffold_new_project(
            name=args.name,
            root=args.root,
            theme=args.theme,
            quality=args.quality,
            first_scene_template=args.template,
        )
    except (FileExistsError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(f"created project: {project_dir}")
    print(f"next: manimkit render {project_dir.name}")
    return 0


def cmd_scene(args: argparse.Namespace) -> int:
    try:
        project_dir = find_project(args.root, args.project)
        scene_path = scaffold_new_scene(
            project_dir=project_dir,
            slug=args.slug,
            template=args.template,
            title=args.title,
        )
    except (FileNotFoundError, FileExistsError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(f"added scene: {scene_path}")
    return 0


def cmd_render(args: argparse.Namespace) -> int:
    if not ensure_manim_available():
        print(
            "error: manim CLI not available. Install with `pip install manim` "
            "or activate the venv where it lives.",
            file=sys.stderr,
        )
        return 1
    try:
        project_dir = find_project(args.root, args.project)
        project = load_project(project_dir)
        quality = resolve_quality(args.quality or project.quality)
    except (FileNotFoundError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    target_scenes = project.scene_order
    if args.scene:
        target_scenes = [s for s in project.scene_order
                         if s.class_name == args.scene
                         or Path(s.file).stem == args.scene
                         or s.file.endswith(f"/{args.scene}.py")]
        if not target_scenes:
            print(f"error: no scene matches '{args.scene}' in {project.project_id}",
                  file=sys.stderr)
            return 1

    for scene in target_scenes:
        try:
            render_scene(project_dir, scene, quality=quality)
        except Exception as e:
            print(f"render failed for {scene.file}::{scene.class_name}: {e}",
                  file=sys.stderr)
            return 1

    if args.scene:
        # single-scene render; skip stitch
        return 0

    if len(project.scene_order) == 0:
        print("project has no scenes registered. Add one via "
              "`manimkit scene <project> <slug>`.")
        return 0

    try:
        final = stitch_outputs(project, quality=quality)
    except Exception as e:
        print(f"stitch failed: {e}", file=sys.stderr)
        return 1
    print(f"done: {final}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    try:
        project_dir = find_project(args.root, args.project)
        project = load_project(project_dir)
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(f"{project.project_id}  ({project.title})  theme={project.theme}  quality={project.quality}")
    if project.subtitle:
        print(f"  {project.subtitle}")
    if not project.scene_order:
        print("  (no scenes yet -- add one with `manimkit scene`)")
        return 0
    for i, s in enumerate(project.scene_order, 1):
        print(f"  {i:02d}. {s.file} :: {s.class_name}   {s.title}")
    return 0


def cmd_bake_texture(args: argparse.Namespace) -> int:
    try:
        from manimkit.scaffolding.bake_texture import bake_cream_lined
    except ImportError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    out = bake_cream_lined(
        output_path=args.output,
        width=args.width,
        height=args.height,
    )
    print(f"baked: {out}")
    return 0


# ---------- parser ----------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="manimkit",
        description="manimkit -- agent-friendly Manim toolkit",
    )
    p.add_argument("--version", action="version", version=f"manimkit {__version__}")
    p.add_argument("--root", default=".",
                   help="root directory to search for projects (default: cwd)")
    sub = p.add_subparsers(dest="command", required=True)

    # new
    p_new = sub.add_parser("new", help="create a new project")
    p_new.add_argument("name")
    p_new.add_argument("--theme", choices=["dark", "paper"], default="dark")
    p_new.add_argument("--quality", default="-ql",
                       help="default render quality (default -ql / 480p15)")
    p_new.add_argument("--template", choices=list(SCENE_TEMPLATES.keys()),
                       default="title",
                       help="template for the first scene (default 'title')")
    p_new.set_defaults(func=cmd_new)

    # scene
    p_scene = sub.add_parser("scene", help="add a scene to a project")
    p_scene.add_argument("project")
    p_scene.add_argument("slug", help="short name like 'intro' or 'method'")
    p_scene.add_argument("--template", choices=list(SCENE_TEMPLATES.keys()),
                         default="blank")
    p_scene.add_argument("--title", default=None,
                         help="human-readable title (default: slug)")
    p_scene.set_defaults(func=cmd_scene)

    # render
    p_render = sub.add_parser("render",
        help="render scenes (all by default) and stitch the final mp4")
    p_render.add_argument("project")
    p_render.add_argument("scene", nargs="?", default=None,
                          help="optional: render one scene (skip stitch)")
    p_render.add_argument("--quality", default=None,
                          help="override project's default quality")
    p_render.set_defaults(func=cmd_render)

    # list
    p_list = sub.add_parser("list", help="print a project's scene_order")
    p_list.add_argument("project")
    p_list.set_defaults(func=cmd_list)

    # bake-texture
    p_bake = sub.add_parser("bake-texture",
        help="generate a cream-lined paper background PNG")
    p_bake.add_argument("output")
    p_bake.add_argument("--width", type=int, default=1920)
    p_bake.add_argument("--height", type=int, default=1080)
    p_bake.set_defaults(func=cmd_bake_texture)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
