from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(
    MeasurementBase, "SyntacticCompressionEfficiencyMeasurement"
)
class SyntacticCompressionEfficiencyMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure the share of removable syntax eliminated safely."""

    type: Literal["SyntacticCompressionEfficiencyMeasurement"] = (
        "SyntacticCompressionEfficiencyMeasurement"
    )

    unit: str = "fraction"

    def calculate(self, before: int, after: int, *, equivalent: bool) -> float:
        if (
            any(type(n) is not int or n < 0 for n in (before, after))
            or type(equivalent) is not bool
        ):
            raise ValueError(
                "Expected nonnegative counts and boolean equivalence"
            )
        value = (
            (max(0.0, 1 - after / before) if before else float(after == 0))
            if equivalent
            else 0.0
        )
        self.update(value)
        return value

    def evaluate(self, before, after, *, equivalent):
        return self.calculate(before, after, equivalent=equivalent)
