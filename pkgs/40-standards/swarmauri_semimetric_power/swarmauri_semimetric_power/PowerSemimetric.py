from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from typing import Any
from pydantic import Field


@ComponentBase.register_type(SemimetricBase, "PowerSemimetric")
class PowerSemimetric(SemimetricBase):
    """Raise an injected metric or distance callable to a finite power
    greater than one."""

    type: Literal["PowerSemimetric"] = "PowerSemimetric"

    metric: Any
    power: float = Field(default=2, gt=1, allow_inf_nan=False)

    def evaluate(self, x, y):
        measure = getattr(self.metric, "evaluate", None) or getattr(
            self.metric, "distance", self.metric
        )
        return float(measure(x, y) ** self.power)
