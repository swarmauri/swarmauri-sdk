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
