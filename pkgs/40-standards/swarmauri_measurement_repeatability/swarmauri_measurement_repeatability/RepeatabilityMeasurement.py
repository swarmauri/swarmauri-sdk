from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "RepeatabilityMeasurement")
class RepeatabilityMeasurement(ScalarMeasurementBase):
    """Measure exact agreement of repeated runs with an initial result."""

    type: Literal["RepeatabilityMeasurement"] = "RepeatabilityMeasurement"
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply pairs of reference and repeated output bytes for the
        same input and settings."""
        results = []
        for a, b in data:
            if type(a) is not bytes or type(b) is not bytes:
                raise TypeError("Expected aligned bytes values")
            results.append(a == b)
        if not results:
            raise ValueError("No comparisons")
        return sum(results) / len(results)
