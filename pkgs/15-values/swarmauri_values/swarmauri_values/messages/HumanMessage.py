from .content import ValidatedContent
from typing import List, Literal, Optional

from pydantic import Field

from .Message import Message
from .content import (
    TextContent as TextContent,
    ImageUrlContent as ImageUrlContent,
    contentItem as contentItem,
)


class HumanMessage(Message):
    content: Optional[str | List[ValidatedContent]]
    role: str = Field(default="user")
    name: Optional[str] = None
    type: Literal["HumanMessage"] = "HumanMessage"
