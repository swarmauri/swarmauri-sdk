from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from PIL import Image
from swarmauri_base.measurements.observations import trials
from PIL import ImageFilter


@ComponentBase.register_type(MeasurementBase, "BlurSurvivalMeasurement")
class BlurSurvivalMeasurement(ScalarMeasurementBase):
    """Measure exact ID recovery after Gaussian blur."""

    type: Literal["BlurSurvivalMeasurement"] = "BlurSurvivalMeasurement"
    unit: str = "fraction"

    @staticmethod
    def transform(image: Image.Image, *, radius: float = 1.0) -> Image.Image:
        """Create a reproducible Gaussian blur trial."""
        return image.filter(ImageFilter.GaussianBlur(radius))

    def calculate(self, data: Any) -> float:
        """Supply (expected bytes, extracted bytes or None) pairs for
        this condition. Use transform on a marked Pillow
        image for a controlled trial."""
        rows = trials(data)
        return sum(a == b for a, b in rows) / len(rows)
