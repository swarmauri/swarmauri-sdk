from importlib.metadata import distribution
import pytest
from swarmauri_message_function import FunctionMessage


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_message_function")
    assert package.version == "0.1.0"
    assert callable(FunctionMessage)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.messages"
    ] == [FunctionMessage]
