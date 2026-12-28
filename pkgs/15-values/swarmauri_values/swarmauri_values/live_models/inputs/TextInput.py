from typing import Literal

from swarmauri_values.live_models.LiveInputData import LiveInputData


class TextInput(LiveInputData):
    kind: Literal["text"] = "text"
    payload: str
    mime_type: str = "text/plain"
    type: Literal["TextInput"] = "TextInput"
