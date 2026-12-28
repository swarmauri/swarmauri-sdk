from importlib.metadata import distribution
import pytest
from swarmauri_message_human import HumanMessage


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_message_human")
    assert package.version == "0.1.0"
    assert callable(HumanMessage)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.messages"
    ] == [HumanMessage]
