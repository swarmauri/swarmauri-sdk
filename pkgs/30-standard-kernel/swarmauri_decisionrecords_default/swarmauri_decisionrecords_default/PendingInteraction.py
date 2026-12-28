"""A single-use question associated with one execution boundary."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.decisions import PendingInteractionBase
from .Decision import Decision


@ComponentBase.register_type(PendingInteractionBase, "PendingInteraction")
class PendingInteraction(PendingInteractionBase):
    """A single-use question associated with one execution boundary."""

    type: Literal["PendingInteraction"] = "PendingInteraction"
    decision: Decision
