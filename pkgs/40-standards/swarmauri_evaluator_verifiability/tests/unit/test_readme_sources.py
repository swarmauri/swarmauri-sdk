"""Validate installed discovery and executable examples."""

import subprocess
import sys
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_evaluator_verifiability import VerifiabilityEvaluator


@pytest.mark.unit
def test_entry_point():
    assert distribution("swarmauri_evaluator_verifiability").version == "0.1.0"
    (entry,) = distribution(
        "swarmauri_evaluator_verifiability"
    ).entry_points.select(
        group="swarmauri.evaluators", name="VerifiabilityEvaluator"
    )
    assert entry.load() is VerifiabilityEvaluator


@pytest.mark.unit
@pytest.mark.parametrize(
    "script,expected", [("quick_start", "ready"), ("usage", "blocked")]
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
