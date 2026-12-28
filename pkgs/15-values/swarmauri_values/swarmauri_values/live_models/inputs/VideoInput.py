from swarmauri_values._binary import BinaryPayload
from typing import Literal

from swarmauri_values.live_models.LiveInputData import LiveInputData


class VideoInput(LiveInputData):
    kind: Literal["video"] = "video"
    payload: BinaryPayload
    mime_type: str = "video/mp4"
    type: Literal["VideoInput"] = "VideoInput"
