from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from PIL import Image
from swarmauri_base.measurements.observations import trials


@ComponentBase.register_type(MeasurementBase, "RotationSurvivalMeasurement")
class RotationSurvivalMeasurement(ScalarMeasurementBase):
    """Measure exact ID recovery after arbitrary-angle rotation."""

    type: Literal["RotationSurvivalMeasurement"] = (
        "RotationSurvivalMeasurement"
    )
    unit: str = "fraction"

    @staticmethod
    def transform(image: Image.Image, *, degrees: float = 5) -> Image.Image:
        """Create a reproducible arbitrary-angle rotation trial."""
        return image.rotate(degrees, Image.Resampling.BICUBIC)

    def calculate(self, data: Any) -> float:
        """Supply (expected bytes, extracted bytes or None) pairs for
        this condition. Use transform on a marked Pillow
        image for a controlled trial."""
        rows = trials(data)
        return sum(a == b for a, b in rows) / len(rows)
