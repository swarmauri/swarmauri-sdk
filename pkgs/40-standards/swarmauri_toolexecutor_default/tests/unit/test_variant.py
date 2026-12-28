import runpy
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase
from swarmauri_toolexecutor_default import ToolExecutor, __version__

pytestmark = pytest.mark.unit


def test_variant():
    dist = distribution("swarmauri_toolexecutor_default")
    assert __version__ == dist.version
    (point,) = dist.entry_points.select(
        group="swarmauri.tool_executors", name="ToolExecutor"
    )
    assert point.load() is ToolExecutor
    assert issubclass(ToolExecutor, ToolExecutorBase)


@pytest.mark.parametrize("example", ["usage.py", "quick_start.py"])
def test_examples(example):
    runpy.run_path(str(Path(__file__).parents[2] / "docs/readme" / example))
