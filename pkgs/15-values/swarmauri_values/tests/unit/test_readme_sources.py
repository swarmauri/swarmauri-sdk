"""Exercise the documented workflows."""

import runpy
from pathlib import Path

import pytest


@pytest.mark.unit
@pytest.mark.parametrize("name", ["quick_start", "usage"])
def test_example(name):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / f"{name}.py")
    )
