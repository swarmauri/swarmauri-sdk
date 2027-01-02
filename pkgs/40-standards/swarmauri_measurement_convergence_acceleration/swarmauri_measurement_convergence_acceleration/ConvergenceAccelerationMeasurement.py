from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(
    MeasurementBase, "ConvergenceAccelerationMeasurement"
)
class ConvergenceAccelerationMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure signed change in convergence velocity."""

    type: Literal["ConvergenceAccelerationMeasurement"] = (
        "ConvergenceAccelerationMeasurement"
    )

    unit: str = "distance/time^2"

    def calculate(self, previous, current, elapsed=1):

        if (
            any(
                type(x) not in (int, float) or not isfinite(x)
                for x in (previous, current, elapsed)
            )
            or elapsed <= 0
        ):
            raise ValueError("Expected velocities and a positive interval")
        result = (current - previous) / elapsed
        if not isfinite(result):
            raise OverflowError("Acceleration out of range")
        self.update(result)
        return result

    def evaluate(self, previous, current, elapsed=1):
        return self.calculate(previous, current, elapsed)
