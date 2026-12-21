import pytest
from swarmauri_base.distributions import DistributionBase
from swarmauri.interface_registry import InterfaceRegistry


@pytest.mark.unit
def test_registered():
    assert (
        InterfaceRegistry.get_interface_for_resource("swarmauri.distributions")
        is DistributionBase
    )


@pytest.mark.unit
def test_divergence_namespace():
    from swarmauri_base.divergences.DivergenceBase import DivergenceBase

    name = "swarmauri.divergences"
    assert InterfaceRegistry.get_interface_for_resource(name) is DivergenceBase
