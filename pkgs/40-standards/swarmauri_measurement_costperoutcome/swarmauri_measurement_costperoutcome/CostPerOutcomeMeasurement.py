from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite


@ComponentBase.register_type(MeasurementBase, "CostPerOutcomeMeasurement")
class CostPerOutcomeMeasurement(MeasurementBase):
    """Divide incurred cost by the number of successful outcomes."""

    type: Literal["CostPerOutcomeMeasurement"] = "CostPerOutcomeMeasurement"
    unit: str = "cost per outcome"

    def evaluate(self, cost, outcomes):
        if any(not isfinite(v) or v < 0 for v in (cost, outcomes)):
            raise ValueError("Expected finite nonnegative quantities")
        self.value = cost / outcomes if outcomes else None
        return self.value
