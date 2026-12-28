from typing import Literal

from swarmauri_values.live_models.LiveEventData import LiveEventData


class InterruptionEvent(LiveEventData):
    kind: Literal["interruption"] = "interruption"
    reason: str | None = None
    type: Literal["InterruptionEvent"] = "InterruptionEvent"
