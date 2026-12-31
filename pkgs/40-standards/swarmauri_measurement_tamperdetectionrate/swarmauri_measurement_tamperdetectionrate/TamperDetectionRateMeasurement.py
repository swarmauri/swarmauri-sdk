from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import flags


@ComponentBase.register_type(MeasurementBase, "TamperDetectionRateMeasurement")
class TamperDetectionRateMeasurement(ScalarMeasurementBase):
    """Measure the fraction of altered records rejected by verification."""

    type: Literal["TamperDetectionRateMeasurement"] = (
        "TamperDetectionRateMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply the actual verifier boolean for every tampered
        record. True means the verifier accepted it."""
        values = flags(data)
        return sum(not v for v in values) / len(values)
