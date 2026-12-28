from typing import Literal

from swarmauri_values.live_models.LiveInputData import LiveInputData


class CommitTurnInput(LiveInputData):
    kind: Literal["commit_turn"] = "commit_turn"
    payload: None = None
    type: Literal["CommitTurnInput"] = "CommitTurnInput"
