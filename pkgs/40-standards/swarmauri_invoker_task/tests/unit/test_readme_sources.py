"""Exercise the installed entry point and both downstream examples."""

import subprocess
import sys
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_core.invocations import IInvoker
from swarmauri_invoker_task import TaskInvoker


@pytest.mark.unit
def test_entry_point():
    (entry,) = distribution("swarmauri_invoker_task").entry_points.select(
        group="swarmauri.invocations", name="TaskInvoker"
    )
    assert entry.load() is TaskInvoker
    assert issubclass(TaskInvoker, IInvoker)


@pytest.mark.unit
@pytest.mark.parametrize(
    "script,expected",
    [("quick_start", "ready completed Winter issue"), ("usage", "completed")],
)
def test_examples(script, expected):
    path = (
        Path(__file__).resolve().parents[2]
        / "docs"
        / "readme"
        / (script + ".py")
    )
    result = subprocess.run(
        [sys.executable, str(path)], capture_output=True, text=True, timeout=60
    )
    assert result.returncode == 0, result.stderr
    assert expected in result.stdout.splitlines()
