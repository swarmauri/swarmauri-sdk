import pytest
from swarmauri_core.clients import IClient
from swarmauri_core.browsers import IBrowser


@pytest.mark.unit
def test_resources():
    assert IClient.__abstractmethods__ == {"supports"}
    assert "new_context" in IBrowser.__abstractmethods__
