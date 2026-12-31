from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import trials


@ComponentBase.register_type(MeasurementBase, "MissRateMeasurement")
class MissRateMeasurement(ScalarMeasurementBase):
    """Measure the fraction of marked trials with no decoded ID."""

    type: Literal["MissRateMeasurement"] = "MissRateMeasurement"
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply nonempty (expected bytes, recovered bytes or None)
        pairs. Missing IDs count as misses."""
        rows = trials(data)
        return sum(got is None for ref, got in rows) / len(rows)
