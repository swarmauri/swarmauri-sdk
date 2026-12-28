from importlib.metadata import distribution
import pytest
from swarmauri_tool_calculator import CalculatorTool


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_tool_calculator")
    assert package.version == "0.1.0"
    assert callable(CalculatorTool)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.tools"
    ] == [CalculatorTool]
