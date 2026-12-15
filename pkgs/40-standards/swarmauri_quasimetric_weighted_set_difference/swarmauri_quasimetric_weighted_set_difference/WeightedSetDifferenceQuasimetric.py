from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.quasimetrics.QuasimetricBase import QuasimetricBase
from collections.abc import Set
from pydantic import Field


@ComponentBase.register_type(
    QuasimetricBase, "WeightedSetDifferenceQuasimetric"
)
class WeightedSetDifferenceQuasimetric(QuasimetricBase):
    """Price additions and removals on finite sets of capabilities."""

    type: Literal["WeightedSetDifferenceQuasimetric"] = (
        "WeightedSetDifferenceQuasimetric"
    )

    addition_cost: float = Field(gt=0, allow_inf_nan=False)
    removal_cost: float = Field(gt=0, allow_inf_nan=False)

    def evaluate(self, x, y):
        if not isinstance(x, Set) or not isinstance(y, Set):
            raise TypeError("Expected sets")
        return len(y - x) * self.addition_cost + len(x - y) * self.removal_cost
