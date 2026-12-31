from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "RelativeConvergenceMeasurement")
class RelativeConvergenceMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure the fraction of an initial gap closed."""

    type: Literal["RelativeConvergenceMeasurement"] = (
        "RelativeConvergenceMeasurement"
    )

    unit: str = "fraction"

    def calculate(self, baseline, current):

        if any(
            type(x) not in (int, float) or not isfinite(x) or x < 0
            for x in (baseline, current)
        ):
            raise ValueError("Expected finite nonnegative distances")
        result = (baseline - current) / baseline if baseline else None
        if result is not None and not isfinite(result):
            raise OverflowError("Relative change out of range")
        self.update(result)
        return result

    def evaluate(self, baseline, current):
        return self.calculate(baseline, current)
