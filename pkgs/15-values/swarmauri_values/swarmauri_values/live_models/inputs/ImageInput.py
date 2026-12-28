from swarmauri_values._binary import BinaryPayload
from typing import Literal

from swarmauri_values.live_models.LiveInputBase import LiveInputBase


class ImageInput(LiveInputBase):
    kind: Literal["image"] = "image"
    payload: BinaryPayload
    mime_type: str = "image/jpeg"
    type: Literal["ImageInput"] = "ImageInput"
