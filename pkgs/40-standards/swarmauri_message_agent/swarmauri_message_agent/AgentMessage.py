from swarmauri_values.messages.content import ValidatedContent
from typing import Any, List, Literal, Optional

from pydantic import Field

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_values.messages import UsageData as UsageData


@ComponentBase.register_type(MessageBase, "AgentMessage")
class AgentMessage(MessageBase):
    content: Optional[str | List[ValidatedContent]] = None
    role: str = Field(default="assistant")
    tool_calls: Optional[List[Any]] = None
    name: Optional[str] = None
    type: Literal["AgentMessage"] = "AgentMessage"
    usage: Optional[UsageData] = None
