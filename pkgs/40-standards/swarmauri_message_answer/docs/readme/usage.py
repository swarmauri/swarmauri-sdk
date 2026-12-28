from swarmauri_message_answer import AnswerMessage

item = AnswerMessage(question_id="q1", answer={"selection": "A"})
assert item.role == "user" and item.answer["selection"] == "A"
payload = item.model_dump_json()
restored = AnswerMessage.model_validate_json(payload)
assert restored.model_dump() == item.model_dump()
