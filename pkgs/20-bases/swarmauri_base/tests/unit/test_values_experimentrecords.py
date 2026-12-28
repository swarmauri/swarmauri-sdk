import pytest
from runpy import run_path
from pathlib import Path

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("file", ["quick_start.py", "usage.py"])
def test_example(file):
    run_path(
        str(Path(__file__).parents[2] / "docs/values/experimentrecords" / file)
    )
