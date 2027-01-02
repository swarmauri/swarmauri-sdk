from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from PIL import Image
from swarmauri_base.measurements.observations import trials
import numpy as np


@ComponentBase.register_type(MeasurementBase, "NoiseSurvivalMeasurement")
class NoiseSurvivalMeasurement(ScalarMeasurementBase):
    """Measure exact ID recovery after additive Gaussian noise."""

    type: Literal["NoiseSurvivalMeasurement"] = "NoiseSurvivalMeasurement"
    unit: str = "fraction"

    @staticmethod
    def transform(
        image: Image.Image, *, sigma: float = 4, seed: int = 0
    ) -> Image.Image:
        """Create a reproducible additive Gaussian noise trial."""
        rng = np.random.default_rng(seed)
        values = np.asarray(image.convert("RGB"), dtype=float)
        return Image.fromarray(
            np.clip(
                np.rint(values + rng.normal(0, sigma, values.shape)), 0, 255
            ).astype(np.uint8)
        )

    def calculate(self, data: Any) -> float:
        """Supply (expected bytes, extracted bytes or None) pairs for
        this condition. Use transform on a marked Pillow
        image for a controlled trial."""
        rows = trials(data)
        return sum(a == b for a, b in rows) / len(rows)
