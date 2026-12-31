from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import numbers


@ComponentBase.register_type(MeasurementBase, "DetectionConfidenceMeasurement")
class DetectionConfidenceMeasurement(ScalarMeasurementBase):
    """Average absolute normalized vote margins within a detection."""

    type: Literal["DetectionConfidenceMeasurement"] = (
        "DetectionConfidenceMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply signed evidence in [-1, 1]. This is a signal
        confidence proxy, not a calibrated probability."""
        values = numbers(data, low=-1, high=1)
        return sum(map(abs, values)) / len(values)
