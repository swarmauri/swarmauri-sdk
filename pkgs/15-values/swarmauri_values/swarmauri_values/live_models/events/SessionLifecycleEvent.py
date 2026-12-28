from typing import Literal

from swarmauri_values.live_models.LiveEventData import LiveEventData


class SessionLifecycleEvent(LiveEventData):
    kind: Literal["session_lifecycle"] = "session_lifecycle"
    state: str
    type: Literal["SessionLifecycleEvent"] = "SessionLifecycleEvent"
