from typing import Literal, Union

from pydantic import ConfigDict, Field
from swarmauri_core.messages.IMessage import IMessage

from pydantic import BaseModel
from uuid import uuid4


class Message(IMessage, BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    content: Union[str, list[dict]]
    role: str
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["Message"] = "Message"

    def get_content(self) -> Union[str, list[dict]]:
        return self.content
