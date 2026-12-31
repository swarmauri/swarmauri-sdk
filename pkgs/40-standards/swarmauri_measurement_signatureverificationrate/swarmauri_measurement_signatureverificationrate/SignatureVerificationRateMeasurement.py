from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import flags


@ComponentBase.register_type(
    MeasurementBase, "SignatureVerificationRateMeasurement"
)
class SignatureVerificationRateMeasurement(ScalarMeasurementBase):
    """Measure the share of genuine records passing signature verification."""

    type: Literal["SignatureVerificationRateMeasurement"] = (
        "SignatureVerificationRateMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply the actual verifier boolean for every genuine record.
        True means the verifier accepted it."""
        values = flags(data)
        return sum(values) / len(values)
