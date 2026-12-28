import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("quick_start", "['doc:123', 'doc:456']"),
        ("usage", "['review', 'fetch']"),
    ],
)
def test_readme(name, expected):
    script = (
        Path(__file__).resolve().parents[2] / "docs" / "readme" / f"{name}.py"
    )
    assert (
        subprocess.check_output(
            [sys.executable, "-I", str(script)], text=True
        ).strip()
        == expected
    )
