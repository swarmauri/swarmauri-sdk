from typing import Literal

from swarmauri_values.live_models.LiveEventData import LiveEventData


class SessionResumptionEvent(LiveEventData):
    kind: Literal["session_resumption"] = "session_resumption"
    token: str | None = None
    resumable: bool = False
    type: Literal["SessionResumptionEvent"] = "SessionResumptionEvent"
