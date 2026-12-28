"""Verify facade lookup without importing default implementations."""

import pytest
from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
def test_value_packages_have_no_facade_targets():
    targets = PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY.values()
    assert not any("records_default." in target for target in targets)
    assert not any(target.startswith("swarmauri_base.") for target in targets)


@pytest.mark.unit
@pytest.mark.parametrize(
    "group, name, package, base_name",
    [
        (
            "swarmauri.messages",
            "AgentMessage",
            "swarmauri_message_agent",
            "MessageBase",
        ),
        (
            "swarmauri.tools",
            "ExpressionTool",
            "swarmauri_tool_dynamic",
            "ToolBase",
        ),
        (
            "swarmauri.messages",
            "QuestionMessage",
            "swarmauri_message_question",
            "MessageBase",
        ),
        (
            "swarmauri.messages",
            "AnswerMessage",
            "swarmauri_message_answer",
            "MessageBase",
        ),
        (
            "swarmauri.parameters",
            "Parameter",
            "swarmauri_parameter_default",
            "ParameterBase",
        ),
        (
            "swarmauri.tool_executors",
            "ToolExecutor",
            "swarmauri_toolexecutor_default",
            "ToolExecutorBase",
        ),
    ],
)
def test_standalone_execution_components(group, name, package, base_name):
    base = InterfaceRegistry.get_interface_for_resource(group)
    assert base.__name__ == base_name
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[f"{group}.{name}"]
        == f"{package}.{name}"
    )
