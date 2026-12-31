from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair


@ComponentBase.register_type(MeasurementBase, "WatermarkCoverageMeasurement")
class WatermarkCoverageMeasurement(ScalarMeasurementBase):
    """Measure the fraction of RGB pixels changed by an overlay."""

    type: Literal["WatermarkCoverageMeasurement"] = (
        "WatermarkCoverageMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Use a clean
        image and a matching marked render in that order."""
        a, b = rgb_pair(data)
        delta = np.abs(np.asarray(a, dtype=np.int16) - np.asarray(b))
        changed = delta.max(axis=2)
        return np.mean(changed > 0)
