"""Validate installed discovery and executable examples."""

import subprocess
import sys
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_intentresolver_llm import LLMIntentResolver


@pytest.mark.unit
def test_entry_point():
    (entry,) = distribution(
        "swarmauri_intentresolver_llm"
    ).entry_points.select(
        group="swarmauri.intent_resolvers", name="LLMIntentResolver"
    )
    assert entry.load() is LLMIntentResolver


@pytest.mark.unit
@pytest.mark.parametrize(
    "script,expected", [("quick_start", "read"), ("usage", "Which brief?")]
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
