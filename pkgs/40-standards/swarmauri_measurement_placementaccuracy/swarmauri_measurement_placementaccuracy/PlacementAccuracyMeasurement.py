from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import numbers


@ComponentBase.register_type(MeasurementBase, "PlacementAccuracyMeasurement")
class PlacementAccuracyMeasurement(ScalarMeasurementBase):
    """Compute intersection over union of mark bounds."""

    type: Literal["PlacementAccuracyMeasurement"] = (
        "PlacementAccuracyMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Pass two (left, top, right, bottom) rectangles in the same
        coordinate space."""
        a, b = data
        x, y, r, s = numbers(a)
        u, v, p, q = numbers(b)
        if r <= x or s <= y or p <= u or q <= v:
            raise ValueError("Expected positive rectangles")
        area = max(0, min(r, p) - max(x, u)) * max(0, min(s, q) - max(y, v))
        return area / ((r - x) * (s - y) + (p - u) * (q - v) - area)
