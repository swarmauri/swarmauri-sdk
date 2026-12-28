from .content import ValidatedContent
from typing import Any, List, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field

from .Message import Message


class UsageData(BaseModel):
    prompt_tokens: Optional[int] = None
    completion_tokens: Optional[int] = None
    total_tokens: Optional[int] = None
    prompt_time: Optional[float] = None
    completion_time: Optional[float] = None
    total_time: Optional[float] = None
    model_config = ConfigDict(extra="allow")


class AgentMessage(Message):
    content: Optional[str | List[ValidatedContent]] = None
    role: str = Field(default="assistant")
    tool_calls: Optional[List[Any]] = None
    name: Optional[str] = None
    type: Literal["AgentMessage"] = "AgentMessage"
    usage: Optional[UsageData] = None
