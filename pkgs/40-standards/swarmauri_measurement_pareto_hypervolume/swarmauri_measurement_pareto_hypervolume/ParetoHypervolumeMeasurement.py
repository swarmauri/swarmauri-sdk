from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.observations import numbers

from math import fsum


def volume(points):
    if len(points[0]) == 1:
        return max(p[0] for p in points)
    cuts = sorted({0.0, *(p[0] for p in points)})
    return fsum(
        (b - a) * volume([p[1:] for p in points if p[0] >= b])
        for a, b in zip(cuts, cuts[1:])
    )


@ComponentBase.register_type(MeasurementBase, "ParetoHypervolumeMeasurement")
class ParetoHypervolumeMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Measure exact dominated volume for maximization objectives."""

    type: Literal["ParetoHypervolumeMeasurement"] = (
        "ParetoHypervolumeMeasurement"
    )

    unit: str = "volume"

    def calculate(self, points, *, reference):
        ref = numbers(reference)
        rows = []
        for point in points:
            rows.append(
                numbers(
                    (a - b for a, b in zip(numbers(point), ref, strict=True)),
                    low=0,
                )
            )
        result = volume(rows) if rows else 0.0
        self.update(numbers([result])[0])
        return result

    evaluate = calculate
