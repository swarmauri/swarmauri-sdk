"""The fixture must reach the container with its formatting defect intact."""

from pathlib import Path

import pytest


@pytest.mark.unit
def test_build_context():
    root = Path(__file__).parents[2]
    folder = root / "src/swarmauri_package_maintenance_demo/workspace"
    dockerfile = (folder / "Dockerfile").read_text()
    for name in ("pyproject.toml", "test_example.py"):
        assert (folder / "fixture" / (name + ".in")).is_file()
        assert (
            f"COPY fixture/{name}.in pkgs/maintenance-demo/{name}"
            in dockerfile
        )
    assert "1+1" in (folder / "fixture/test_example.py.in").read_text()
