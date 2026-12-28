import pytest

from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
def test_missingness_agent_citizenship():
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[
            "swarmauri.agents.MissingnessAgent"
        ]
        == "swarmauri_agent_missingness.MissingnessAgent"
    )
