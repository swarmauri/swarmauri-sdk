from importlib.metadata import distribution
import pytest
from swarmauri_tool_codeextractor import CodeExtractorTool


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_tool_codeextractor")
    assert package.version == "0.1.0"
    assert callable(CodeExtractorTool)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.tools"
    ] == [CodeExtractorTool]
