from pathlib import Path
import runpy

import pytest


@pytest.mark.parametrize("name", ["quick_start", "usage"])
@pytest.mark.unit
def test_readme_example(name):
    source = (
        Path(__file__).resolve().parents[2] / "docs" / "readme" / f"{name}.py"
    )
    runpy.run_path(str(source), run_name="__main__")
