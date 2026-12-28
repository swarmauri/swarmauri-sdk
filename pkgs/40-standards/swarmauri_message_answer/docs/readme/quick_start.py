from swarmauri_message_answer import AnswerMessage

item = AnswerMessage(question_id="q1", answer={"selection": "A"})
assert item.role == "user" and item.answer["selection"] == "A"
