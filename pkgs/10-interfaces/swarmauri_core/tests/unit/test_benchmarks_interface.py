import inspect
import pytest
from swarmauri_core.benchmarks import IBenchmark


@pytest.mark.unit
def test_interface():
    assert inspect.isabstract(IBenchmark)
    with pytest.raises(TypeError):
        IBenchmark()
