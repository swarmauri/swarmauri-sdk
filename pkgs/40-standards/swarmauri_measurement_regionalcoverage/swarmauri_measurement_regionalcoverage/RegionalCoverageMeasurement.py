from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair


@ComponentBase.register_type(MeasurementBase, "RegionalCoverageMeasurement")
class RegionalCoverageMeasurement(ScalarMeasurementBase):
    """Measure the proportion of image regions touched by a mark."""

    type: Literal["RegionalCoverageMeasurement"] = (
        "RegionalCoverageMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply (clean, marked, grid rows, grid columns). Count
        nonempty changed regions equally."""
        a, b, h, w = data
        a, b = rgb_pair((a, b))
        if not (1 <= h <= a.height and 1 <= w <= a.width):
            raise ValueError("Invalid grid")
        mask = np.any(np.asarray(a) != np.asarray(b), axis=2)
        return np.mean(
            [
                tile.any()
                for strip in np.array_split(mask, h)
                for tile in np.array_split(strip, w, axis=1)
            ]
        )
