from typing import Any, Literal

from pydantic import Field

from swarmauri_values.live_models.LiveEventBase import LiveEventBase


class ToolCallEvent(LiveEventBase):
    kind: Literal["tool_call"] = "tool_call"
    call_id: str
    tool_name: str
    arguments: dict[str, Any] = Field(default_factory=dict)
    type: Literal["ToolCallEvent"] = "ToolCallEvent"
