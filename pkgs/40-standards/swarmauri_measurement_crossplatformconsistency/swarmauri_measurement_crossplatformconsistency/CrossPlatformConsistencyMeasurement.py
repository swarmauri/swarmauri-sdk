from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(
    MeasurementBase, "CrossPlatformConsistencyMeasurement"
)
class CrossPlatformConsistencyMeasurement(ScalarMeasurementBase):
    """Measure exact agreement with a reference on another platform."""

    type: Literal["CrossPlatformConsistencyMeasurement"] = (
        "CrossPlatformConsistencyMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply (reference platform, other platform, reference bytes,
        other bytes). Platforms must differ."""
        results = []
        for left, right, a, b in data:
            if (
                not all(
                    isinstance(p, str) and p.strip() for p in (left, right)
                )
                or left.strip().casefold() == right.strip().casefold()
            ):
                raise ValueError("Expected two distinct platforms")
            if type(a) is not bytes or type(b) is not bytes:
                raise TypeError("Expected aligned bytes values")
            results.append(a == b)
        if not results:
            raise ValueError("No comparisons")
        return sum(results) / len(results)
