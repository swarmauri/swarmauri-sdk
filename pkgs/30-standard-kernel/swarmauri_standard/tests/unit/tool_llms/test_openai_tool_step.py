import importlib
import re
import sys

import httpx
import pytest
from swarmauri_core.tool_llms import IToolStepModel, ToolStepResult

from swarmauri_standard.tool_llms.OpenAIToolModel import OpenAIToolModel

LEGACY_MODULE = "swarmauri_standard.llms.OpenAIToolModel"
EXPECTED_WARNING = (
    "Importing OpenAIToolModel from swarmauri.llms is deprecated and will be "
    "removed in a future version. Please use 'from "
    "swarmauri_standard.tool_llms import OpenAIToolModel' or 'from "
    "swarmauri.tool_llms import OpenAIToolModel' instead."
)


pytestmark = pytest.mark.unit


@pytest.fixture(autouse=True)
def _restore_legacy_module():
    """Restore both import caches after testing a fresh import."""
    name = LEGACY_MODULE
    parent, _, attribute = name.rpartition(".")
    namespace = vars(importlib.import_module(parent))
    missing = object()
    old_module = sys.modules.get(name, missing)
    old_attribute = namespace.get(attribute, missing)
    try:
        yield
    finally:
        for cache, key, old in (
            (sys.modules, name, old_module),
            (namespace, attribute, old_attribute),
        ):
            if old is missing:
                cache.pop(key, None)
            else:
                cache[key] = old


def import_legacy_openai():
    sys.modules.pop(LEGACY_MODULE, None)
    with pytest.warns(
        DeprecationWarning, match=re.escape(EXPECTED_WARNING)
    ) as record:
        module = importlib.import_module(LEGACY_MODULE)
    # Dependencies may emit other warnings during a fresh import.
    messages = [
        str(item.message)
        for item in record
        if issubclass(item.category, DeprecationWarning)
        and str(item.message) == EXPECTED_WARNING
    ]
    assert messages == [EXPECTED_WARNING]
    return module.OpenAIToolModel


def test_legacy_import_emits_deprecation_warning():
    cls = import_legacy_openai()
    assert cls.__name__ == "OpenAIToolModel"


@pytest.mark.parametrize("model_source", ["canonical", "legacy"])
def test_proposal_round_trips_without_dispatch(model_source, monkeypatch):
    model_type = (
        OpenAIToolModel
        if model_source == "canonical"
        else import_legacy_openai()
    )
    model = model_type(api_key="test")
    assert isinstance(model, IToolStepModel)
    proposal = {
        "role": "assistant",
        "tool_calls": [
            {
                "id": "call-1",
                "type": "function",
                "function": {"name": "echo", "arguments": "{}"},
            }
        ],
    }
    received = []

    def post(url, *, json, **_kwargs):
        received.append(json)
        assert url.endswith("/chat/completions")
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={"choices": [{"message": proposal}]},
        )

    monkeypatch.setattr(httpx, "post", post)
    history = model.initial_tool_history("Echo")
    step = model.propose_step(history, {})
    output = model.format_tool_results(
        [ToolStepResult(step.calls[0], {"status": "denied"})]
    )
    model.propose_step(history + step.items + output, {})
    assert received[1]["messages"][-1] == {
        "role": "tool",
        "tool_call_id": "call-1",
        "content": '{"status": "denied"}',
    }
