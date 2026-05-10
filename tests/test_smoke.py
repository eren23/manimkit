"""Smoke tests. Run with `pytest tests/`.

These tests focus on import correctness and CLI plumbing. They do NOT run a
full manim render -- that is exercised by the examples in `examples/`.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest


def test_top_level_imports():
    import manimkit
    from manimkit import dark, paper, primitives  # noqa: F401

    assert manimkit.__version__ != ""


def test_theme_palettes_are_hex():
    from manimkit.themes import dark, paper

    for name in ["BG", "FG", "ACCENT", "GOOD", "WARN", "DETAIL"]:
        v = getattr(dark, name)
        assert isinstance(v, str) and v.startswith("#") and len(v) in (4, 7), (
            f"dark.{name} should be hex string, got {v!r}"
        )
    for name in ["PAPER_BG", "INK", "RED_INK", "MARGIN"]:
        v = getattr(paper, name)
        assert isinstance(v, str) and v.startswith("#") and len(v) in (4, 7)


def test_primitives_are_importable():
    from manimkit.primitives import (
        arrows, callouts, charts, code, diagrams,
        grids, math, shapes, text, titles, transitions,
    )
    assert callable(titles.title_card)
    assert callable(charts.bar_chart)
    assert callable(diagrams.pipeline_diagram)
    assert callable(callouts.annotated_callout)
    assert callable(code.code_block)


def test_quality_resolution():
    from manimkit.pipeline.quality import (
        QUALITY_TO_RESOLUTION, resolve_quality, resolution_for,
    )

    assert resolve_quality("-ql") == "-ql"
    assert resolve_quality("low") == "-ql"
    assert resolve_quality("HIGH") == "-qh"
    assert resolve_quality("1080p60") == "-qh"
    assert resolution_for("-ql") == "480p15"
    assert resolution_for("high") == "1080p60"
    with pytest.raises(ValueError):
        resolve_quality("bogus")


def test_scaffold_new_project(tmp_path: Path):
    from manimkit.scaffolding import new_project, new_scene

    project_dir = new_project(name="Smoke Test", root=tmp_path, theme="dark",
                              first_scene_template="title")
    assert project_dir.exists()
    assert (project_dir / "project.json").exists()
    config = json.loads((project_dir / "project.json").read_text())
    assert config["theme"] == "dark"
    assert len(config["scene_order"]) == 1

    # Add a second scene.
    new_scene(project_dir=project_dir, slug="method", template="diagram")
    config2 = json.loads((project_dir / "project.json").read_text())
    assert len(config2["scene_order"]) == 2
    assert config2["scene_order"][1]["class"] == "MethodScene"


def test_examples_have_valid_project_json():
    import manimkit  # to find package root
    pkg_root = Path(manimkit.__file__).resolve().parent.parent
    examples = pkg_root / "examples"
    if not examples.exists():
        pytest.skip("examples not installed")
    for example_dir in examples.iterdir():
        if not example_dir.is_dir():
            continue
        config = example_dir / "project.json"
        assert config.exists(), f"missing project.json in {example_dir}"
        data = json.loads(config.read_text())
        assert "scene_order" in data
        for entry in data["scene_order"]:
            scene_file = example_dir / entry["file"]
            assert scene_file.exists(), f"scene file missing: {scene_file}"
