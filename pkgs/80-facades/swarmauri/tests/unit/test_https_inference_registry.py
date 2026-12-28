import pytest
from swarmauri_base.inference_servers import InferenceServerBase

from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
def test_inference_server_discovery():
    group = "swarmauri.inference_servers"
    assert (
        InterfaceRegistry.get_interface_for_resource(group)
        is InferenceServerBase
    )
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[
            f"{group}.LlamaCppInferenceServer"
        ]
        == "swarmauri_llm_llamacpp.LlamaCppInferenceServer"
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "family, component, package",
    [
        (
            "authority_strategies",
            "BrokerAuthorityStrategy",
            "authoritystrategy_broker",
        ),
        (
            "authority_strategies",
            "DelegatedAuthorityStrategy",
            "authoritystrategy_delegated",
        ),
        (
            "authority_strategies",
            "WorkloadAuthorityStrategy",
            "authoritystrategy_workload",
        ),
        ("schema_converters", "ToolSchemaConverter", "schemaconverter_tool"),
        (
            "schema_converters",
            "ChatCompletionsSchemaConverter",
            "schemaconverter_chatcompletions",
        ),
    ],
)
def test_delegation_components(family, component, package):
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            f"swarmauri.{family}.{component}"
        ]
        == f"swarmauri_{package}.{component}"
    )
