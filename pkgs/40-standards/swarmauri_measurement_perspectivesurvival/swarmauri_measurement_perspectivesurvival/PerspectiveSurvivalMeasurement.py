from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from PIL import Image
from swarmauri_base.measurements.observations import trials


@ComponentBase.register_type(MeasurementBase, "PerspectiveSurvivalMeasurement")
class PerspectiveSurvivalMeasurement(ScalarMeasurementBase):
    """Measure exact ID recovery after perspective distortion."""

    type: Literal["PerspectiveSurvivalMeasurement"] = (
        "PerspectiveSurvivalMeasurement"
    )
    unit: str = "fraction"

    @staticmethod
    def transform(image: Image.Image, *, amount: float = 0.04) -> Image.Image:
        """Create a reproducible perspective distortion trial."""
        return image.transform(
            image.size,
            Image.Transform.PERSPECTIVE,
            (1, 0, 0, 0, 1, 0, amount / image.width, 0),
            resample=Image.Resampling.BICUBIC,
        )

    def calculate(self, data: Any) -> float:
        """Supply (expected bytes, extracted bytes or None) pairs for
        this condition. Use transform on a marked Pillow
        image for a controlled trial."""
        rows = trials(data)
        return sum(a == b for a, b in rows) / len(rows)
