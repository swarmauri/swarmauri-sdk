"""Stored message data remains readable by the registered owner."""

import pytest
from swarmauri_message_system.SystemMessage import SystemMessage


@pytest.mark.unit
def test_stored_message():
    fields = {"content": "guide"}
    message = SystemMessage(**fields)
    assert message.role == "system"
    payload = dict(fields, type="SystemMessage", role="system", id="original")
    restored = SystemMessage.model_validate(payload)
    encoded = restored.model_dump(mode="json")
    for key, value in payload.items():
        if isinstance(value, dict):
            assert value.items() <= encoded[key].items()
        else:
            assert encoded[key] == value
    assert (
        SystemMessage.model_validate_json(restored.model_dump_json())
        == restored
    )
