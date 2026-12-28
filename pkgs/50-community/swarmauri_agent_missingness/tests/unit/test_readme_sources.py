"""Validate installed discovery and executable examples."""

import subprocess
import sys
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_agent_missingness import MissingnessAgent


@pytest.mark.unit
def test_entry_point():
    assert distribution("swarmauri_agent_missingness").version == "0.1.0"
    (entry,) = distribution("swarmauri_agent_missingness").entry_points.select(
        group="swarmauri.agents", name="MissingnessAgent"
    )
    assert entry.load() is MissingnessAgent


@pytest.mark.unit
@pytest.mark.parametrize(
    "script,expected", [("quick_start", "25.0"), ("usage", "1 0")]
)
def test_examples(script, expected):
    path = (
        Path(__file__).resolve().parents[2] / "docs/readme" / (script + ".py")
    )
    result = subprocess.run(
        [sys.executable, str(path)], capture_output=True, text=True, timeout=45
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip().splitlines()[-1] == expected
