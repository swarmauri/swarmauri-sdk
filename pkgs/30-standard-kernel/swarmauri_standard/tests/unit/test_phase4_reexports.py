"""Compatibility imports must reuse the registered implementation."""

from importlib import import_module

import pytest


@pytest.mark.unit
@pytest.mark.parametrize(
    "module, package, name",
    [
        ("messages", "swarmauri_message_question", "QuestionMessage"),
        ("messages", "swarmauri_message_answer", "AnswerMessage"),
        ("tools", "swarmauri_parameter_default", "Parameter"),
        ("tools", "swarmauri_toolexecutor_default", "ToolExecutor"),
    ],
)
def test_legacy_class_is_the_standalone_variant(module, package, name):
    old = import_module(f"swarmauri_standard.{module}.{name}")
    assert getattr(old, name) is getattr(import_module(package), name)


@pytest.mark.unit
def test_message_and_dynamic_tool_compatibility():
    from swarmauri_message_agent import AgentMessage, UsageData
    from swarmauri_standard.tools._tool_factory import build_tool_from_spec
    from swarmauri_tool_dynamic import build_tool_from_spec as implementation

    module = import_module("swarmauri_standard.messages.AgentMessage")
    assert module.AgentMessage is AgentMessage
    assert module.UsageData is UsageData
    assert build_tool_from_spec is implementation
