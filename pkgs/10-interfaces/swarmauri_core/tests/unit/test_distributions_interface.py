import inspect
import pytest
from swarmauri_core.distributions import IDistribution


@pytest.mark.unit
def test_interface():
    assert inspect.isabstract(IDistribution)
    with pytest.raises(TypeError):
        IDistribution()
