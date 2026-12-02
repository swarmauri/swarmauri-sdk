from importlib import metadata
from pathlib import Path

import pytest


@pytest.mark.unit
def test_readme_example_sources():
    root = Path(__file__).resolve().parents[2]
    for name in ("quick_start.py", "usage.py"):
        source = root / "docs" / "readme" / name
        compile(source.read_text(encoding="utf-8"), str(source), "exec")


@pytest.mark.unit
def test_component_entry_point():
    distribution = metadata.distribution("swarmauri_skill_image_generation")
    assert distribution.version == "0.1.0"
    entry = next(
        ep
        for ep in distribution.entry_points
        if ep.group == "swarmauri.skills" and ep.name == "ImageGenerationSkill"
    )
    assert entry.load().__name__ == "ImageGenerationSkill"
