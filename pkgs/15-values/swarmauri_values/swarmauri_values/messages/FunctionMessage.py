from typing import Any, Literal, Optional

from pydantic import Field

from .Message import Message


class FunctionMessage(Message):
    content: str
    role: Literal["tool"] = Field(default="tool")
    tool_call_id: str
    name: str
    type: Literal["FunctionMessage"] = "FunctionMessage"
    usage: Optional[Any] = (
        # 🚧 Placeholder for CompletionUsage(input_tokens, output_tokens,
        # completion time, etc)
        None
    )
