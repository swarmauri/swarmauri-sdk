from typing import Literal

from swarmauri_values.live_models.LiveEventData import LiveEventData


class SessionErrorEvent(LiveEventData):
    kind: Literal["session_error"] = "session_error"
    message: str
    code: str | None = None
    recoverable: bool = False
    type: Literal["SessionErrorEvent"] = "SessionErrorEvent"
