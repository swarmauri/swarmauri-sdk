from typing import Literal

from swarmauri_values.live_models.LiveEventData import LiveEventData


class TextDeltaEvent(LiveEventData):
    kind: Literal["text_delta"] = "text_delta"
    payload: str
    type: Literal["TextDeltaEvent"] = "TextDeltaEvent"
