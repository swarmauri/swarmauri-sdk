from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "StatisticalPowerMeasurement")
class StatisticalPowerMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Estimate empirical test power under a specified alternative."""

    type: Literal["StatisticalPowerMeasurement"] = (
        "StatisticalPowerMeasurement"
    )

    unit: str = "fraction"

    def calculate(self, decisions) -> float:
        rows = tuple(decisions)
        if not rows or any(type(x) is not bool for x in rows):
            raise ValueError("Expected boolean rejection outcomes")
        value = sum(rows) / len(rows)
        self.update(value)
        return value

    def evaluate(self, decisions) -> float:
        return self.calculate(decisions)

    def required_size(self, experiments, *, target=0.8):
        if (
            not experiments
            or type(target) not in (int, float)
            or not 0 < target <= 1
            or any(type(n) is not int or n < 1 for n in experiments)
        ):
            raise ValueError("Expected positive sizes and target power")
        return min(
            (
                n
                for n, rows in experiments.items()
                if self.calculate(rows) >= target
            ),
            default=None,
        )
