"""Stored message data remains readable by the registered owner."""

import pytest
from swarmauri_message_function.FunctionMessage import FunctionMessage


@pytest.mark.unit
def test_stored_message():
    fields = {"name": "tool", "content": "ok", "tool_call_id": "a"}
    message = FunctionMessage(**fields)
    assert message.role == "tool"
    payload = dict(fields, type="FunctionMessage", role="tool", id="original")
    restored = FunctionMessage.model_validate(payload)
    encoded = restored.model_dump(mode="json")
    for key, value in payload.items():
        if isinstance(value, dict):
            assert value.items() <= encoded[key].items()
        else:
            assert encoded[key] == value
    assert (
        FunctionMessage.model_validate_json(restored.model_dump_json())
        == restored
    )
