from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "BitErrorRateMeasurement")
class BitErrorRateMeasurement(ScalarMeasurementBase):
    """Measure flipped bits per compared bit."""

    type: Literal["BitErrorRateMeasurement"] = "BitErrorRateMeasurement"
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Pass aligned nonempty bytes of the same length as a pair.
        Record absent payloads separately as misses."""
        ref, actual = data
        if (
            not isinstance(ref, bytes)
            or not isinstance(actual, bytes)
            or not ref
            or len(ref) != len(actual)
        ):
            raise ValueError("Expected aligned nonempty byte strings")
        return sum((a ^ b).bit_count() for a, b in zip(ref, actual)) / (
            len(ref) * 8
        )
