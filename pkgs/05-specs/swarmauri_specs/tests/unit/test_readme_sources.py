"""Run the two offline README examples."""

import runpy
from pathlib import Path

import pytest


@pytest.mark.unit
@pytest.mark.parametrize(
    ("example", "expected"),
    [("quick_start", "example.org"), ("usage", "hello")],
)
def test_readme_example(example, expected, capsys):
    path = Path(__file__).parents[2] / "docs" / "readme" / f"{example}.py"
    runpy.run_path(str(path))
    assert capsys.readouterr().out.strip() == expected
