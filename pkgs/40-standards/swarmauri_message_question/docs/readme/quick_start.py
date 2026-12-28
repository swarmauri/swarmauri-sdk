from swarmauri_message_question import QuestionMessage

item = QuestionMessage(content="Choose a file", choices=["A", "B"])
assert item.role == "assistant" and item.choices == ["A", "B"]
