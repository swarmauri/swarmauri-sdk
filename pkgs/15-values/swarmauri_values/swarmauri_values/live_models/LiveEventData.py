"""Portable live-session event."""

from typing import Any, Literal

from pydantic import ConfigDict, Field
from swarmauri_core.live_models.ILiveEvent import ILiveEvent

from pydantic import BaseModel


class LiveEventData(ILiveEvent, BaseModel):
    kind: str = "event"
    payload: Any = None
    correlation: dict[str, str | None] = Field(default_factory=dict)
    type: Literal["LiveEventBase"] = "LiveEventBase"

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    def get_payload(self) -> Any:
        return self.payload
