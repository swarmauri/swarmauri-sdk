"""A snapshot of the messages and rolling summary at planning time."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.conversations import CompactionPlanBase


@ComponentBase.register_type(CompactionPlanBase, "CompactionPlan")
class CompactionPlan(CompactionPlanBase):
    """A snapshot of the messages and rolling summary at planning time."""

    type: Literal["CompactionPlan"] = "CompactionPlan"
