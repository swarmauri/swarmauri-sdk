from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "BitsPerPixelMeasurement")
class BitsPerPixelMeasurement(ScalarMeasurementBase):
    """Measure payload bit density per image pixel."""

    type: Literal["BitsPerPixelMeasurement"] = "BitsPerPixelMeasurement"
    unit: str = "bits per pixel"

    def calculate(self, data: Any) -> float:
        """Supply positive integer (payload bits, width, height).
        Exclude framing overhead for net density."""
        bits, w, h = data
        if any(type(x) is not int or x <= 0 for x in (bits, w, h)):
            raise ValueError("Expected positive bit and image dimensions")
        return bits / (w * h)
