import pytest

from swarmauri_llm_gemini import GeminiToolModel
from swarmauri_toolkit_default.Toolkit import Toolkit
from swarmauri_tool_addition.AdditionTool import AdditionTool


@pytest.mark.unit
def test_gemini_tool_results_receive_a_correlation_id():
    model = GeminiToolModel(api_key="test-key")
    toolkit = Toolkit()
    toolkit.add_tool(AdditionTool())

    _, function_messages = model._process_tool_calls(
        [
            {
                "functionCall": {
                    "name": "AdditionTool",
                    "args": {"x": 1, "y": 2},
                }
            }
        ],
        toolkit,
        [],
    )

    assert len(function_messages) == 1
    assert function_messages[0].tool_call_id.startswith("gemini-")
