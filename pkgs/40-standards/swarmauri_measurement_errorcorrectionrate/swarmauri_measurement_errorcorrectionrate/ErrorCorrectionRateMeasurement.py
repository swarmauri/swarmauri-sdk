from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "ErrorCorrectionRateMeasurement")
class ErrorCorrectionRateMeasurement(ScalarMeasurementBase):
    """Measure the share of initially wrong symbols restored by decoding."""

    type: Literal["ErrorCorrectionRateMeasurement"] = (
        "ErrorCorrectionRateMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply (reference, before, after) byte strings. Only
        initially damaged symbols enter the denominator."""
        ref, before, after = data
        if not all(
            isinstance(v, bytes) and len(v) == len(ref)
            for v in (ref, before, after)
        ):
            raise ValueError("Expected aligned bytes")
        fixed = [c == a for a, b, c in zip(ref, before, after) if a != b]
        if not fixed:
            raise ValueError("No initial errors")
        return sum(fixed) / len(fixed)
