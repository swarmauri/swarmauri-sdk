from importlib.metadata import distribution
import pytest
from swarmauri_chat_support import format_messages


@pytest.mark.unit
def test_export():
    package = distribution("swarmauri_chat_support")
    assert package.version == "0.1.0"
    assert callable(format_messages)
    assert not package.entry_points
