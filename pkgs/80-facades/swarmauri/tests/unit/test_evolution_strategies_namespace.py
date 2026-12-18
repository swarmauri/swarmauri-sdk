import pytest
from swarmauri_base.evolution_strategies import EvolutionStrategyBase
from swarmauri.interface_registry import InterfaceRegistry


@pytest.mark.unit
def test_registered():
    assert (
        InterfaceRegistry.get_interface_for_resource(
            "swarmauri.evolution_strategies"
        )
        is EvolutionStrategyBase
    )
