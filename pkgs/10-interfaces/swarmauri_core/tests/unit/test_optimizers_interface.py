import inspect
import pytest
from swarmauri_core.optimizers import IOptimizer


@pytest.mark.unit
def test_interface():
    assert inspect.isabstract(IOptimizer)
    with pytest.raises(TypeError):
        IOptimizer()
