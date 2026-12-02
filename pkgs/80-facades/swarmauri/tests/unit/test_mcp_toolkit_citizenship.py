import pytest

from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
def test_mcp_toolkit_has_second_class_citizenship():
    resource_path = "swarmauri.toolkits.MCPToolkit"
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[resource_path]
        == "swarmauri_toolkit_mcpclient.MCPToolkit"
    )
    assert resource_path not in PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY
