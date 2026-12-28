"""Stored message data remains readable by the registered owner."""

import pytest
from swarmauri_message_human.HumanMessage import HumanMessage


@pytest.mark.unit
def test_stored_message():
    fields = {
        "content": [{"type": "image_url", "image_url": {"url": "missing.png"}}]
    }
    message = HumanMessage(**fields)
    assert message.role == "user"
    payload = dict(fields, type="HumanMessage", role="user", id="original")
    restored = HumanMessage.model_validate(payload)
    encoded = restored.model_dump(mode="json")
    for key, value in payload.items():
        if isinstance(value, dict):
            assert value.items() <= encoded[key].items()
        else:
            assert encoded[key] == value
    assert (
        HumanMessage.model_validate_json(restored.model_dump_json())
        == restored
    )
