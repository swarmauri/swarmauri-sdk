from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite
from swarmauri_base.measurements.pairwise import (
    cosine,
    coordinate_delta,
    coordinates,
)
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(
    MeasurementBase, "DirectionalAlignmentMeasurement"
)
class DirectionalAlignmentMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure movement along the direction to a target."""

    type: Literal["DirectionalAlignmentMeasurement"] = (
        "DirectionalAlignmentMeasurement"
    )

    unit: str = "cosine"

    def calculate(self, previous, current, target):

        if len(previous) == 0 or any(
            type(x) not in (int, float) or not isfinite(x)
            for v in (previous, current, target)
            for x in v
        ):
            raise ValueError("Expected nonempty finite numeric vectors")
        step = [
            coordinate_delta(x, y) for x, y in coordinates(current, previous)
        ]
        goal = [
            coordinate_delta(x, y) for x, y in coordinates(target, previous)
        ]
        result = cosine(step, goal) if any(step) and any(goal) else None
        self.update(result)
        return result

    def evaluate(self, previous, current, target):
        return self.calculate(previous, current, target)
