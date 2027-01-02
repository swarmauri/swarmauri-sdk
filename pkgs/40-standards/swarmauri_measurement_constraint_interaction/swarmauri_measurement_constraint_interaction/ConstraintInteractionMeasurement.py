from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import fsum, isfinite
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(
    MeasurementBase, "ConstraintInteractionMeasurement"
)
class ConstraintInteractionMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure pairwise and higher order factorial contrasts."""

    type: Literal["ConstraintInteractionMeasurement"] = (
        "ConstraintInteractionMeasurement"
    )

    unit: str = "contrast"

    def calculate(self, data, *, factors):
        """Average a mixed finite difference over all other factors."""
        if not isinstance(data, dict) or not data or isinstance(factors, str):
            raise ValueError("Expected factorial cells and a factor set")
        if any(not isinstance(k, frozenset) for k in data):
            raise ValueError("Cells must be keyed by frozensets")
        universe = frozenset().union(*data)
        chosen = frozenset(factors)
        if (
            len(chosen) < 2
            or not chosen <= universe
            or len(data) != 2 ** len(universe)
        ):
            raise ValueError("Need a complete design and at least two factors")
        if any(
            type(x) not in (int, float) or not isfinite(x)
            for x in data.values()
        ):
            raise ValueError("Expected finite scalar outcomes")
        value = fsum(
            (-1) ** len(chosen - k) * x for k, x in data.items()
        ) / 2 ** len(universe - chosen)
        self.update(value)
        return value

    evaluate = calculate
