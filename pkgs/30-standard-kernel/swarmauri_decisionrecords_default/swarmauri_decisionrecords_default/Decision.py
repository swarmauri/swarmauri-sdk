"""Propose a task transition or a transition for one named binding."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.decisions import DecisionBase


@ComponentBase.register_type(DecisionBase, "Decision")
class Decision(DecisionBase):
    """Propose a task transition or a transition for one named binding."""

    type: Literal["Decision"] = "Decision"
