from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from PIL import Image
from swarmauri_base.measurements.observations import trials


@ComponentBase.register_type(MeasurementBase, "ScreenshotSurvivalMeasurement")
class ScreenshotSurvivalMeasurement(ScalarMeasurementBase):
    """Measure exact ID recovery after screen capture."""

    type: Literal["ScreenshotSurvivalMeasurement"] = (
        "ScreenshotSurvivalMeasurement"
    )
    unit: str = "fraction"

    @staticmethod
    def transform(image: Image.Image, *, scale: float = 0.8) -> Image.Image:
        """Create a reproducible screen capture trial."""
        return image.convert("RGB").resize(
            (round(image.width * scale), round(image.height * scale)),
            Image.Resampling.BILINEAR,
        )

    def calculate(self, data: Any) -> float:
        """Supply (expected bytes, extracted bytes or None) pairs for
        this condition. Use transform on a marked Pillow
        image for a controlled trial. The resize proxy
        simulates display resampling. Real screenshot
        results require captured inputs."""
        rows = trials(data)
        return sum(a == b for a, b in rows) / len(rows)
