import importlib
import re
import sys

import httpx
import pytest
from swarmauri_core.tool_llms import IToolStepModel, ToolStepResult

from swarmauri_standard.tool_llms.GeminiToolModel import GeminiToolModel

LEGACY_MODULE = "swarmauri_standard.llms.GeminiToolModel"
EXPECTED_WARNING = (
    "Importing GeminiToolModel from swarmauri.llms is deprecated and will be "
    "removed in a future version. Please use 'from "
    "swarmauri_standard.tool_llms import GeminiToolModel' or 'from "
    "swarmauri.tool_llms import GeminiToolModel' instead."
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


def import_legacy_gemini():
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
    return module.GeminiToolModel


def test_legacy_import_emits_deprecation_warning():
    cls = import_legacy_gemini()
    assert cls.__name__ == "GeminiToolModel"


@pytest.mark.parametrize("model_source", ["canonical", "legacy"])
def test_preserves_native_parts_and_correlates_optional_ids(
    model_source, monkeypatch
):
    model_type = (
        GeminiToolModel
        if model_source == "canonical"
        else import_legacy_gemini()
    )
    model = model_type(api_key="test")
    assert isinstance(model, IToolStepModel)
    native = {
        "role": "model",
        "parts": [
            {
                "functionCall": {"id": "native", "name": "echo"},
                "thoughtSignature": "opaque",
            },
            {"functionCall": {"name": "echo"}},
        ],
    }

    def post(url, **_kwargs):
        assert url.endswith(":generateContent")
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={"candidates": [{"content": native}]},
        )

    monkeypatch.setattr(httpx, "post", post)
    step = model.propose_step(model.initial_tool_history("Echo"), {})
    assert step.items == [native]
    assert step.calls[0].call_id != step.calls[1].call_id
    response = model.format_tool_results(
        [ToolStepResult(call, None) for call in step.calls]
    )
    assert response == [
        {
            "role": "user",
            "parts": [
                {
                    "functionResponse": {
                        "name": "echo",
                        "id": "native",
                        "response": {"result": None},
                    }
                },
                {
                    "functionResponse": {
                        "name": "echo",
                        "response": {"result": None},
                    }
                },
            ],
        }
    ]
