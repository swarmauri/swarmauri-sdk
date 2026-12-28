from swarmauri_values._binary import BinaryPayload
from typing import Literal

from pydantic import Field

from swarmauri_values.live_models.LiveEventData import LiveEventData


class AudioDeltaEvent(LiveEventData):
    kind: Literal["audio_delta"] = "audio_delta"
    payload: BinaryPayload
    mime_type: str = "audio/pcm"
    sample_rate: int = Field(default=24000, gt=0)
    channels: int = Field(default=1, gt=0)
    type: Literal["AudioDeltaEvent"] = "AudioDeltaEvent"
