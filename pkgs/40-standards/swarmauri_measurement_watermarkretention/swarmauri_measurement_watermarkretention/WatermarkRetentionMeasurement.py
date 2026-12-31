from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair


@ComponentBase.register_type(MeasurementBase, "WatermarkRetentionMeasurement")
class WatermarkRetentionMeasurement(ScalarMeasurementBase):
    """Measure which fraction of altered pixels remains inside a crop."""

    type: Literal["WatermarkRetentionMeasurement"] = (
        "WatermarkRetentionMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply (original, marked, (left, top, right, bottom)) using
        exclusive end coordinates on the source grid."""
        a, b, box = data
        a, b = rgb_pair((a, b))
        x, y, r, s = box
        if not (0 <= x < r <= a.width and 0 <= y < s <= a.height):
            raise ValueError("Crop outside image")
        mask = np.any(np.asarray(a) != np.asarray(b), axis=2)
        if not mask.any():
            raise ValueError("No changed pixels")
        return mask[y:s, x:r].sum() / mask.sum()
