from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from math import isfinite
from statistics import median
from swarmauri_measurement_theil_sen_slope import (
    TheilSenSlopeMeasurement,
    validate,
)


@ComponentBase.register_type(MeasurementBase, "TheilSenInterceptMeasurement")
class TheilSenInterceptMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Estimate the intercept of a robust trend line."""

    type: Literal["TheilSenInterceptMeasurement"] = (
        "TheilSenInterceptMeasurement"
    )

    unit: str = "value"
    method: Literal["joint", "separate"] = "joint"

    def calculate(self, times, values, *, slope=None) -> float:
        validate(times, values)
        if slope is None:
            slope = TheilSenSlopeMeasurement().evaluate(times, values)
        if type(slope) not in (int, float) or not isfinite(slope):
            raise ValueError("Expected finite slope")
        if self.method == "joint":
            result = median(y - slope * t for t, y in zip(times, values))
        else:
            result = median(values) - slope * median(times)
        if not isfinite(result):
            raise OverflowError("Unrepresentable intercept")
        self.update(result)
        return result

    def evaluate(self, times, values, *, slope=None) -> float:
        return self.calculate(times, values, slope=slope)
