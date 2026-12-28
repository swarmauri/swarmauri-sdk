import runpy
from pathlib import Path
import pytest


@pytest.mark.example
@pytest.mark.parametrize("example", ["quick_start", "usage"])
def test_readme(example):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / (example + ".py"))
    )
