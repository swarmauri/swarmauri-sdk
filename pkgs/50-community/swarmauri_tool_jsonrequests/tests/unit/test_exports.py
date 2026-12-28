from importlib.metadata import distribution
import pytest
from swarmauri_tool_jsonrequests import JSONRequestsTool


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_tool_jsonrequests")
    assert package.version == "0.1.0"
    assert callable(JSONRequestsTool)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.tools"
    ] == [JSONRequestsTool]
