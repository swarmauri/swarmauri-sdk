import pytest
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry
from swarmauri.interface_registry import InterfaceRegistry


@pytest.mark.unit
def test_resources():
    for family in ("clients", "browsers"):
        assert InterfaceRegistry.INTERFACE_IMPORT_PATHS[
            "swarmauri." + family
        ].endswith("Base")
    registry = PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY
    assert (
        registry["swarmauri.clients.WebMCPClient"]
        == "swarmauri_client_webmcp.WebMCPClient"
    )
    assert (
        sum(
            v.startswith("swarmauri_toolkit_browser.Browser")
            and v.endswith("Tool")
            for v in registry.values()
        )
        == 25
    )
