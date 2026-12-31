from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "ParetoDominanceMeasurement")
class ParetoDominanceMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Test strict Pareto dominance with mixed objectives."""

    type: Literal["ParetoDominanceMeasurement"] = "ParetoDominanceMeasurement"

    unit: str = "boolean"

    def calculate(self, left, right, directions):

        if (
            not len(directions)
            or len(left) != len(right)
            or len(left) != len(directions)
        ):
            raise ValueError("Expected aligned nonempty objectives")
        if any(
            type(x) not in (int, float) or not isfinite(x)
            for row in (left, right)
            for x in row
        ) or any(d not in ("min", "max") for d in directions):
            raise ValueError("Expected finite coordinates and min/max")
        pairs = [
            (a, b) if d == "max" else (b, a)
            for a, b, d in zip(left, right, directions)
        ]
        result = all(a >= b for a, b in pairs) and any(a > b for a, b in pairs)
        self.update(result)
        return result

    def evaluate(self, left, right, directions):
        return self.calculate(left, right, directions)
