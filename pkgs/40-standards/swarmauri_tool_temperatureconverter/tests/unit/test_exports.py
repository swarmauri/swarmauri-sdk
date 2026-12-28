from importlib.metadata import distribution
import pytest
from swarmauri_tool_temperatureconverter import TemperatureConverterTool


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_tool_temperatureconverter")
    assert package.version == "0.1.0"
    assert callable(TemperatureConverterTool)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.tools"
    ] == [TemperatureConverterTool]
