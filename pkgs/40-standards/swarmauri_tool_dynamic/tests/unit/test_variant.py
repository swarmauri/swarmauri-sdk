import runpy
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_tool_dynamic import ExpressionTool, __version__

pytestmark = pytest.mark.unit


def test_variant():
    dist = distribution("swarmauri_tool_dynamic")
    assert __version__ == dist.version
    (point,) = dist.entry_points.select(
        group="swarmauri.tools", name="ExpressionTool"
    )
    assert point.load() is ExpressionTool
    assert issubclass(ExpressionTool, ToolBase)


@pytest.mark.parametrize("example", ["usage.py", "quick_start.py"])
def test_examples(example):
    runpy.run_path(str(Path(__file__).parents[2] / "docs/readme" / example))
