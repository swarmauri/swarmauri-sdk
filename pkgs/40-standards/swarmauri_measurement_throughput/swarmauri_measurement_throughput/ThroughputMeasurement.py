from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite
from swarmauri_base.measurements.contracts import ThroughputMeasurementBase


@ComponentBase.register_type(MeasurementBase, "ThroughputMeasurement")
class ThroughputMeasurement(ThroughputMeasurementBase):
    """Measure completed outcomes per unit of elapsed time."""

    type: Literal["ThroughputMeasurement"] = "ThroughputMeasurement"
    unit: str = "outcomes per time"

    def evaluate(self, outcomes: int, elapsed: float) -> float | None:
        if any(not isfinite(v) or v < 0 for v in (outcomes, elapsed)):
            raise ValueError("Expected finite nonnegative quantities")
        self.value = outcomes / elapsed if elapsed else None
        return self.value
