"""Validate installed discovery and executable examples."""

import subprocess
import sys
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_skill_human_interaction import HumanInteractionSkill


@pytest.mark.unit
def test_entry_point():
    (entry,) = distribution(
        "swarmauri_skill_human_interaction"
    ).entry_points.select(
        group="swarmauri.skills", name="HumanInteractionSkill"
    )
    assert entry.load() is HumanInteractionSkill


@pytest.mark.unit
@pytest.mark.parametrize(
    "script,expected",
    [
        ("quick_start", "human-interaction"),
        ("usage", "ask, clarify, confirm, approve"),
    ],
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
