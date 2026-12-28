"""Stored message data remains readable by the registered owner."""

import pytest
from swarmauri_message_question.QuestionMessage import QuestionMessage


@pytest.mark.unit
def test_stored_message():
    fields = {"content": "Continue?", "question_id": "q"}
    message = QuestionMessage(**fields)
    assert message.role == "assistant"
    payload = dict(
        fields, type="QuestionMessage", role="assistant", id="original"
    )
    restored = QuestionMessage.model_validate(payload)
    encoded = restored.model_dump(mode="json")
    for key, value in payload.items():
        if isinstance(value, dict):
            assert value.items() <= encoded[key].items()
        else:
            assert encoded[key] == value
    assert (
        QuestionMessage.model_validate_json(restored.model_dump_json())
        == restored
    )
