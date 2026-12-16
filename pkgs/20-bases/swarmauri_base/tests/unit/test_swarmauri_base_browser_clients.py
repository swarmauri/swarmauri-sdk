import pytest
from swarmauri_base.clients import ClientBase
from swarmauri_base.browsers import BrowserBase


@pytest.mark.unit
def test_resources():
    assert ClientBase.model_fields["resource"].default == "Client"
    assert BrowserBase.model_fields["resource"].default == "Browser"
