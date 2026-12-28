import pytest
from swarmauri_base.evolution_strategies import EvolutionStrategyBase
from swarmauri_core.evolution_strategies import IEvolutionStrategy


@pytest.mark.unit
def test_resource():
    assert issubclass(EvolutionStrategyBase, IEvolutionStrategy)
    assert (
        EvolutionStrategyBase.model_fields["resource"].default
        == "EvolutionStrategy"
    )
