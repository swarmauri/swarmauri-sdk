from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.observations import numbers


@ComponentBase.register_type(MeasurementBase, "EquivalenceMeasurement")
class EquivalenceMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Test interval containment within practical equivalence bounds."""

    type: Literal["EquivalenceMeasurement"] = "EquivalenceMeasurement"

    unit: str = "decision"

    def calculate(self, interval, *, margin):
        lo, hi = numbers(interval)
        bound = numbers([margin], low=0)[0]
        if lo > hi or not bound:
            raise ValueError("Ordered interval and positive margin required")
        result = -bound < lo <= hi < bound
        self.update(int(result))
        return result

    evaluate = calculate
