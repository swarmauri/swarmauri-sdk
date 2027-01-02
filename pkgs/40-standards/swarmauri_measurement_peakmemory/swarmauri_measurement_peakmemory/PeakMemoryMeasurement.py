from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "PeakMemoryMeasurement")
class PeakMemoryMeasurement(ScalarMeasurementBase):
    """Measure the maximum observed memory consumption in bytes."""

    type: Literal["PeakMemoryMeasurement"] = "PeakMemoryMeasurement"
    unit: str = "bytes"

    def calculate(self, data: Any) -> float:
        """Supply nonnegative integer samples in bytes from one memory
        source. Sampling can miss short peaks."""
        values = list(data)
        if not values or any(type(x) is not int or x < 0 for x in values):
            raise ValueError("Expected nonnegative byte counts")
        return max(values)
