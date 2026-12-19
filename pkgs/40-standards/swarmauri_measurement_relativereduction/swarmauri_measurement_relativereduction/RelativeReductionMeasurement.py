from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite
from swarmauri_base.measurements.contracts import (
    QuantityComparisonMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "RelativeReductionMeasurement")
class RelativeReductionMeasurement(QuantityComparisonMeasurementBase):
    """Calculate fractional savings relative to a positive
    baseline."""

    type: Literal["RelativeReductionMeasurement"] = (
        "RelativeReductionMeasurement"
    )
    unit: str = "fraction"

    def evaluate(self, baseline: float, current: float) -> float | None:
        if any(not isfinite(v) or v < 0 for v in (baseline, current)):
            raise ValueError("Expected finite nonnegative quantities")
        self.value = 1 - current / baseline if baseline else None
        return self.value
