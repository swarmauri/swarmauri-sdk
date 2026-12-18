import pytest
from swarmauri_base.distributions import DistributionBase
from swarmauri.interface_registry import InterfaceRegistry


@pytest.mark.unit
def test_registered():
    assert (
        InterfaceRegistry.get_interface_for_resource("swarmauri.distributions")
        is DistributionBase
    )
