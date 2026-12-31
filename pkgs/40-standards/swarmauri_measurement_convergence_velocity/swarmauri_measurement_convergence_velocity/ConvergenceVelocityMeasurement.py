from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "ConvergenceVelocityMeasurement")
class ConvergenceVelocityMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure signed distance reduction per time unit."""

    type: Literal["ConvergenceVelocityMeasurement"] = (
        "ConvergenceVelocityMeasurement"
    )

    unit: str = "distance/time"

    def calculate(self, previous, current, elapsed=1):

        if (
            any(
                type(x) not in (int, float) or not isfinite(x)
                for x in (previous, current, elapsed)
            )
            or min(previous, current) < 0
            or elapsed <= 0
        ):
            raise ValueError("Expected distances and a positive interval")
        result = (previous - current) / elapsed
        if not isfinite(result):
            raise OverflowError("Velocity out of range")
        self.update(result)
        return result

    def evaluate(self, previous, current, elapsed=1):
        return self.calculate(previous, current, elapsed)
