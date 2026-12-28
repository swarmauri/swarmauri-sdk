import inspect
import pytest
from swarmauri_core.transports import ITransportCapabilities


def test_capability_contract():
    assert inspect.isabstract(ITransportCapabilities)
    with pytest.raises(TypeError):
        ITransportCapabilities()
