"""A point-in-time view of the actions a host is willing to consider."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.decisions import DecisionObservationBase
from .Decision import Decision


@ComponentBase.register_type(DecisionObservationBase, "DecisionObservation")
class DecisionObservation(DecisionObservationBase):
    """A point-in-time view of the actions a host is willing to consider."""

    type: Literal["DecisionObservation"] = "DecisionObservation"
    allowed: tuple[Decision, ...]
