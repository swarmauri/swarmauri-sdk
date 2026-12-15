from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.quasimetrics.QuasimetricBase import QuasimetricBase
from pydantic import Field


@ComponentBase.register_type(QuasimetricBase, "AsymmetricHammingQuasimetric")
class AsymmetricHammingQuasimetric(QuasimetricBase):
    """Price bit changes on equal length binary vectors."""

    type: Literal["AsymmetricHammingQuasimetric"] = (
        "AsymmetricHammingQuasimetric"
    )

    set_cost: float = Field(gt=0, allow_inf_nan=False)
    clear_cost: float = Field(gt=0, allow_inf_nan=False)

    def distance(self, x, y):
        cost = 0.0
        for a, b in zip(x, y, strict=True):
            if a not in (0, 1) or b not in (0, 1):
                raise ValueError("Expected binary digits")
            if a != b:
                cost += self.set_cost if b else self.clear_cost
        return cost
