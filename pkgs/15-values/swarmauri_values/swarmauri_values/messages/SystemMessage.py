from typing import Literal

from pydantic import Field

from .Message import Message


class SystemMessage(Message):
    content: str
    role: str = Field(default="system")
    type: Literal["SystemMessage"] = "SystemMessage"
