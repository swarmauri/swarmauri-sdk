import pytest
from swarmauri_base.search_strategies import SearchStrategyBase
from swarmauri.interface_registry import InterfaceRegistry


@pytest.mark.unit
def test_registered():
    assert (
        InterfaceRegistry.get_interface_for_resource(
            "swarmauri.search_strategies"
        )
        is SearchStrategyBase
    )
