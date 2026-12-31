from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair


@ComponentBase.register_type(MeasurementBase, "PSNRMeasurement")
class PSNRMeasurement(ScalarMeasurementBase):
    """Compute full-reference peak signal-to-noise ratio."""

    type: Literal["PSNRMeasurement"] = "PSNRMeasurement"
    unit: str = "dB"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Identical
        images return positive infinity."""
        a, b = rgb_pair(data)
        mse = np.mean((np.asarray(a, dtype=float) - np.asarray(b)) ** 2)
        return 10 * np.log10(255**2 / mse) if mse else float("inf")
