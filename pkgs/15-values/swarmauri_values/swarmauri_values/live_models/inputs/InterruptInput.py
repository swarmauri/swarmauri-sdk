from typing import Literal

from swarmauri_values.live_models.LiveInputData import LiveInputData


class InterruptInput(LiveInputData):
    kind: Literal["interrupt"] = "interrupt"
    payload: None = None
    type: Literal["InterruptInput"] = "InterruptInput"
