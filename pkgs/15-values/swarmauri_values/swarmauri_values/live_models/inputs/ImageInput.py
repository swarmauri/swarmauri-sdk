from swarmauri_values._binary import BinaryPayload
from typing import Literal

from swarmauri_values.live_models.LiveInputData import LiveInputData


class ImageInput(LiveInputData):
    kind: Literal["image"] = "image"
    payload: BinaryPayload
    mime_type: str = "image/jpeg"
    type: Literal["ImageInput"] = "ImageInput"
