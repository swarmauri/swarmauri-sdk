"""Stored message data remains readable by the registered owner."""

import pytest
from swarmauri_message_answer.AnswerMessage import AnswerMessage


@pytest.mark.unit
def test_stored_message():
    fields = {"question_id": "q", "answer": {"approved": False}}
    message = AnswerMessage(**fields)
    assert message.role == "user"
    payload = dict(fields, type="AnswerMessage", role="user", id="original")
    restored = AnswerMessage.model_validate(payload)
    encoded = restored.model_dump(mode="json")
    for key, value in payload.items():
        if isinstance(value, dict):
            assert value.items() <= encoded[key].items()
        else:
            assert encoded[key] == value
    assert (
        AnswerMessage.model_validate_json(restored.model_dump_json())
        == restored
    )
