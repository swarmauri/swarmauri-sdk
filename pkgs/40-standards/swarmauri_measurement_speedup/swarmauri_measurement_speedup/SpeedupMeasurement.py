from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite
from swarmauri_base.measurements.contracts import (
    QuantityComparisonMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "SpeedupMeasurement")
class SpeedupMeasurement(QuantityComparisonMeasurementBase):
    """Compare elapsed time against the original duration as a
    ratio."""

    type: Literal["SpeedupMeasurement"] = "SpeedupMeasurement"
    unit: str = "factor"

    def evaluate(self, baseline: float, current: float) -> float | None:
        if any(not isfinite(v) or v < 0 for v in (baseline, current)):
            raise ValueError("Expected finite nonnegative quantities")
        self.value = baseline / current if current else None
        return self.value
