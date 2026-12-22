"""Run both examples against the checkout."""

from pathlib import Path
import runpy

import pytest


@pytest.mark.unit
@pytest.mark.parametrize(
    ("script", "expected"),
    [("quick_start", "return x + y"), ("usage", "return await fetch()")],
)
def test_readme_example(
    script: str, expected: str, capsys: pytest.CaptureFixture[str]
) -> None:
    root = Path(__file__).resolve().parents[2]
    runpy.run_path(str(root / "docs" / "readme" / f"{script}.py"))
    assert expected in capsys.readouterr().out
