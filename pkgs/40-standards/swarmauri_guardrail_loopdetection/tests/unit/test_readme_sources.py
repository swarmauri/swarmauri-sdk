import runpy
from pathlib import Path

import pytest


@pytest.mark.unit
@pytest.mark.parametrize("name", ["quick_start", "usage"])
def test_readme_example(name):
    source = (
        Path(__file__).resolve().parents[2] / "docs" / "readme" / f"{name}.py"
    )
    runpy.run_path(str(source), run_name="__main__")
