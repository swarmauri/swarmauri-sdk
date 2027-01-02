from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair


@ComponentBase.register_type(MeasurementBase, "TileUniformityMeasurement")
class TileUniformityMeasurement(ScalarMeasurementBase):
    """Measure equality of coverage across a tile grid."""

    type: Literal["TileUniformityMeasurement"] = "TileUniformityMeasurement"
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply (clean, marked, rows, columns). Return one minus the
        coefficient of variation clipped to zero. Empty
        patterns score zero."""
        a, b, h, w = data
        a, b = rgb_pair((a, b))
        if not (1 <= h <= a.height and 1 <= w <= a.width) or h * w < 2:
            raise ValueError("Expected at least two tiles")
        mask = np.any(np.asarray(a) != np.asarray(b), axis=2)
        rates = [
            tile.mean()
            for strip in np.array_split(mask, h)
            for tile in np.array_split(strip, w, axis=1)
        ]
        return (
            max(0.0, 1 - np.std(rates) / np.mean(rates)) if any(rates) else 0.0
        )
