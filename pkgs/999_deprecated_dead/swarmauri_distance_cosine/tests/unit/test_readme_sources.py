"""Exercise both migration paths in the README."""

from pathlib import Path
from runpy import run_path

import pytest


@pytest.mark.unit
@pytest.mark.parametrize("example", ["quick_start", "usage"])
def test_readme_example(example):
    root = Path(__file__).resolve().parents[2]
    run_path(str(root / "docs" / "readme" / f"{example}.py"))
