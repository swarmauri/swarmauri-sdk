from typing import Any, Literal

from swarmauri_values.live_models.LiveInputData import LiveInputData


class ToolResultInput(LiveInputData):
    kind: Literal["tool_result"] = "tool_result"
    call_id: str
    payload: Any
    is_error: bool = False
    type: Literal["ToolResultInput"] = "ToolResultInput"
