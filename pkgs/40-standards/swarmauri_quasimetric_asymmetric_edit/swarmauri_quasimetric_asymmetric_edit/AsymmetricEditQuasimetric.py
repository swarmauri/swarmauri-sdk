from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.quasimetrics.QuasimetricBase import QuasimetricBase
from pydantic import Field


@ComponentBase.register_type(QuasimetricBase, "AsymmetricEditQuasimetric")
class AsymmetricEditQuasimetric(QuasimetricBase):
    """Find minimum directed edit cost between strings with unit
    substitution cost."""

    type: Literal["AsymmetricEditQuasimetric"] = "AsymmetricEditQuasimetric"

    insertion_cost: float = Field(gt=0, allow_inf_nan=False)
    deletion_cost: float = Field(gt=0, allow_inf_nan=False)

    def evaluate(self, x, y):
        if not isinstance(x, str) or not isinstance(y, str):
            raise TypeError("Expected strings")
        prev = [i * self.insertion_cost for i in range(len(y) + 1)]
        for i, a in enumerate(x, 1):
            row = [i * self.deletion_cost]
            for j, b in enumerate(y, 1):
                row.append(
                    min(
                        prev[j] + self.deletion_cost,
                        row[-1] + self.insertion_cost,
                        prev[j - 1] + (a != b),
                    )
                )
            prev = row
        return prev[-1]
