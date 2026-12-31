from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair


@ComponentBase.register_type(MeasurementBase, "MeanDeltaMeasurement")
class MeanDeltaMeasurement(ScalarMeasurementBase):
    """Measure mean absolute channel change over affected pixels."""

    type: Literal["MeanDeltaMeasurement"] = "MeanDeltaMeasurement"
    unit: str = "RGB levels"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Use a clean
        image and a matching marked render in that order."""
        a, b = rgb_pair(data)
        delta = np.abs(np.asarray(a, dtype=np.int16) - np.asarray(b))
        changed = delta.max(axis=2)
        return (
            delta.sum() / (3 * np.count_nonzero(changed))
            if changed.any()
            else 0
        )
