from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "WatermarkLatencyMeasurement")
class WatermarkLatencyMeasurement(ScalarMeasurementBase):
    """Measure elapsed milliseconds for a complete watermark operation."""

    type: Literal["WatermarkLatencyMeasurement"] = (
        "WatermarkLatencyMeasurement"
    )
    unit: str = "ms"

    def calculate(self, data: Any) -> float:
        """Pass integer start and end readings from one monotonic
        nanosecond clock."""
        start, end = data
        if type(start) is not int or type(end) is not int or end < start:
            raise ValueError("Expected ordered clock readings")
        return (end - start) / 1e6
