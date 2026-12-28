from importlib.metadata import distribution
import pytest
from swarmauri_conversation_default import Conversation


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_conversation_default")
    assert package.version == "0.1.0"
    assert callable(Conversation)
    assert [
        ep.load()
        for ep in package.entry_points
        if ep.group == "swarmauri.conversations"
    ] == [Conversation]
