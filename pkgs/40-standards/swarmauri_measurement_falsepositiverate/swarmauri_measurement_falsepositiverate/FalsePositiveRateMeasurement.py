from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import counts


@ComponentBase.register_type(MeasurementBase, "FalsePositiveRateMeasurement")
class FalsePositiveRateMeasurement(ScalarMeasurementBase):
    """Measure any detected ID on unmarked controls."""

    type: Literal["FalsePositiveRateMeasurement"] = (
        "FalsePositiveRateMeasurement"
    )
    unit: str = "fraction"

    @staticmethod
    def from_counts(hits: int, total: int) -> float:
        hits, total = counts(hits, total)
        return hits / total

    def calculate(self, data: Any) -> float:
        """Pass bytes or None for each negative control. Use
        from_counts for preaggregated hits."""
        values = list(data)
        if any(v is not None and not isinstance(v, bytes) for v in values):
            raise TypeError("Expected decoded bytes or None")
        return self.from_counts(
            sum(v is not None for v in values), len(values)
        )
