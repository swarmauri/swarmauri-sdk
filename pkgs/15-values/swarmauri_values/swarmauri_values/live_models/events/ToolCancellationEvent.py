from typing import Literal

from swarmauri_values.live_models.LiveEventData import LiveEventData


class ToolCancellationEvent(LiveEventData):
    kind: Literal["tool_cancellation"] = "tool_cancellation"
    call_id: str
    reason: str | None = None
    type: Literal["ToolCancellationEvent"] = "ToolCancellationEvent"
