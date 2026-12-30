from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import trials


@ComponentBase.register_type(
    MeasurementBase, "IncorrectPayloadRateMeasurement"
)
class IncorrectPayloadRateMeasurement(ScalarMeasurementBase):
    """Count incorrect nonmissing IDs as a fraction of all trials."""

    type: Literal["IncorrectPayloadRateMeasurement"] = (
        "IncorrectPayloadRateMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply nonempty (expected bytes, recovered bytes or None)
        pairs. Missing IDs count as misses."""
        rows = trials(data)
        return sum(got is not None and got != ref for ref, got in rows) / len(
            rows
        )
