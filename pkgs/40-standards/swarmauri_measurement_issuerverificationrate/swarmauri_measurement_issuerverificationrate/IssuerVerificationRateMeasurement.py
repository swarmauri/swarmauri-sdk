from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(
    MeasurementBase, "IssuerVerificationRateMeasurement"
)
class IssuerVerificationRateMeasurement(ScalarMeasurementBase):
    """Measure correct issuer decisions against expected issuer policies."""

    type: Literal["IssuerVerificationRateMeasurement"] = (
        "IssuerVerificationRateMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply (expected authorization, observed authorization)
        boolean pairs."""
        results = []
        for a, b in data:
            if type(a) is not bool or type(b) is not bool:
                raise TypeError("Expected aligned bool values")
            results.append(a == b)
        if not results:
            raise ValueError("No comparisons")
        return sum(results) / len(results)
