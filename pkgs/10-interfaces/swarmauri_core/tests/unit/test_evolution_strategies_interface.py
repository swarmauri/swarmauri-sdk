import inspect
import pytest
from swarmauri_core.evolution_strategies import IEvolutionStrategy


@pytest.mark.unit
def test_interface():
    assert inspect.isabstract(IEvolutionStrategy)
    with pytest.raises(TypeError):
        IEvolutionStrategy()
