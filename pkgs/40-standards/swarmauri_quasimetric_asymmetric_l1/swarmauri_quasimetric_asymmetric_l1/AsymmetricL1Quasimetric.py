from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.quasimetrics.QuasimetricBase import QuasimetricBase
from math import fsum
from swarmauri_base.measurements.pairwise import coordinates, _difference
from pydantic import Field


@ComponentBase.register_type(QuasimetricBase, "AsymmetricL1Quasimetric")
class AsymmetricL1Quasimetric(QuasimetricBase):
    """Price increases and decreases separately on finite vectors."""

    type: Literal["AsymmetricL1Quasimetric"] = "AsymmetricL1Quasimetric"

    increase_cost: float = Field(gt=0, allow_inf_nan=False)
    decrease_cost: float = Field(gt=0, allow_inf_nan=False)

    def evaluate(self, x, y):
        return fsum(
            _difference(a, b)
            * (self.increase_cost if b > a else self.decrease_cost)
            for a, b in coordinates(x, y)
        )
