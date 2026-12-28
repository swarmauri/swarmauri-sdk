from typing import Literal

from pydantic import JsonValue

from .Message import Message


class AnswerMessage(Message):
    """Record the answer to a particular question."""

    content: str = ""
    role: Literal["user"] = "user"
    type: Literal["AnswerMessage"] = "AnswerMessage"
    question_id: str
    answer: JsonValue
