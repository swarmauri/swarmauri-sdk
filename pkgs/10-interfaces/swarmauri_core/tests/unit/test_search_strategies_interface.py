import inspect
import pytest
from swarmauri_core.search_strategies import ISearchStrategy


@pytest.mark.unit
def test_interface():
    assert inspect.isabstract(ISearchStrategy)
    with pytest.raises(TypeError):
        ISearchStrategy()
