"""Wire shape tests independent of provider clients."""

from types import SimpleNamespace

import pytest
from swarmauri_schemaconverter_chatcompletions.payloads import (
    chat_payload,
    format_messages,
    tool_payload,
)


@pytest.mark.unit
def test_only_wire_fields_are_serialized():
    def dump(include, exclude_none):
        assert exclude_none
        assert set(include) == {
            "content",
            "role",
            "name",
            "tool_call_id",
            "tool_calls",
        }
        return {"role": "user", "content": "hello"}

    assert format_messages([SimpleNamespace(model_dump=dump)]) == [
        {"role": "user", "content": "hello"}
    ]


@pytest.mark.unit
def test_payload_options_follow_the_provider():
    model = SimpleNamespace(
        name="example",
        include_usage=True,
        _schema_convert_tools=lambda tools: list(tools),
    )
    chat = chat_payload(
        model,
        [],
        temperature=0.5,
        max_tokens=10,
        top_p=1,
        enable_json=True,
        stop=None,
        stream=True,
    )
    assert chat["stream_options"] == {"include_usage": True}
    assert chat["response_format"] == {"type": "json_object"}
    tool = tool_payload(
        model, [], SimpleNamespace(tools=["double"]), None, 0.5, 10
    )
    assert tool["tools"] == ["double"]
    assert tool["tool_choice"] == "auto"
    assert "tools" not in tool_payload(model, [], None, None, 0.5, 10)
