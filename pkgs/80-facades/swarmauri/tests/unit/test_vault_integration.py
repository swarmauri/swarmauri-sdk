import pytest

from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
def test_registry():
    for family in (
        "credential_providers",
        "credential_brokers",
        "authenticators",
        "vaults",
    ):
        name = "swarmauri." + family
        assert InterfaceRegistry.get_interface_for_resource(name) is not None
        assert any(
            k.startswith(name + ".")
            for k in PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY
        )
