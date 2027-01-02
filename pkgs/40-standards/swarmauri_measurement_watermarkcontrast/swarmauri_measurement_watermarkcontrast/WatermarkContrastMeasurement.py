from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair


@ComponentBase.register_type(MeasurementBase, "WatermarkContrastMeasurement")
class WatermarkContrastMeasurement(ScalarMeasurementBase):
    """Measure luminance contrast against the clean pixels."""

    type: Literal["WatermarkContrastMeasurement"] = (
        "WatermarkContrastMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Use a clean
        image and a matching marked render in that order."""
        a, b = rgb_pair(data)
        delta = np.abs(np.asarray(a, dtype=np.int16) - np.asarray(b))
        changed = delta.max(axis=2)
        return (
            np.mean(
                np.abs(
                    np.asarray(a.convert("L"), float)
                    - np.asarray(b.convert("L"))
                )[changed > 0]
            )
            / 255
            if changed.any()
            else 0
        )
