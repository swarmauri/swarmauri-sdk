from typing import Literal

from pydantic import Field

from swarmauri_values.live_models.LiveEventData import LiveEventData


class UsageEvent(LiveEventData):
    kind: Literal["usage"] = "usage"
    payload: dict[str, int] = Field(default_factory=dict)
    type: Literal["UsageEvent"] = "UsageEvent"
