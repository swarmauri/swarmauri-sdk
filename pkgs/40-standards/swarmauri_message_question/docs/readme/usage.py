from swarmauri_message_question import QuestionMessage

item = QuestionMessage(content="Choose a file", choices=["A", "B"])
assert item.role == "assistant" and item.choices == ["A", "B"]
payload = item.model_dump_json()
restored = QuestionMessage.model_validate_json(payload)
assert restored.model_dump() == item.model_dump()
