from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from math import isfinite
from statistics import median
from itertools import combinations


def validate(times, values):
    if (
        len(times) < 2
        or len(times) != len(values)
        or any(
            type(x) not in (int, float) or not isfinite(x)
            for x in (*times, *values)
        )
        or any(a >= b for a, b in zip(times, times[1:]))
    ):
        raise ValueError("Need finite series and strictly increasing times")


@ComponentBase.register_type(MeasurementBase, "TheilSenSlopeMeasurement")
class TheilSenSlopeMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Estimate a robust slope from ordered observations."""

    type: Literal["TheilSenSlopeMeasurement"] = "TheilSenSlopeMeasurement"

    unit: str = "value/time"

    def calculate(self, times, values) -> float:
        validate(times, values)
        slopes = []
        for i, j in combinations(range(len(times)), 2):
            dt = times[j] - times[i]
            rate = (values[j] - values[i]) / dt
            if not isfinite(dt) or not isfinite(rate):
                raise OverflowError("Unrepresentable time span or slope")
            slopes.append(rate)
        result = median(slopes)
        if not isfinite(result):
            raise OverflowError("Unrepresentable slope")
        self.update(result)
        return result

    def evaluate(self, times, values) -> float:
        return self.calculate(times, values)
