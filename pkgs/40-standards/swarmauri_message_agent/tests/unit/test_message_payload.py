"""Stored message data remains readable by the registered owner."""

import pytest
from swarmauri_message_agent.AgentMessage import AgentMessage


@pytest.mark.unit
def test_stored_message():
    fields = {"content": "ok", "usage": {"total_tokens": 4}}
    message = AgentMessage(**fields)
    assert message.role == "assistant"
    payload = dict(
        fields, type="AgentMessage", role="assistant", id="original"
    )
    restored = AgentMessage.model_validate(payload)
    encoded = restored.model_dump(mode="json")
    for key, value in payload.items():
        if isinstance(value, dict):
            assert value.items() <= encoded[key].items()
        else:
            assert encoded[key] == value
    assert (
        AgentMessage.model_validate_json(restored.model_dump_json())
        == restored
    )
