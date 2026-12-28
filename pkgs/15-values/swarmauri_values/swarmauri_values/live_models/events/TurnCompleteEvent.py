from typing import Literal

from swarmauri_values.live_models.LiveEventData import LiveEventData


class TurnCompleteEvent(LiveEventData):
    kind: Literal["turn_complete"] = "turn_complete"
    type: Literal["TurnCompleteEvent"] = "TurnCompleteEvent"
