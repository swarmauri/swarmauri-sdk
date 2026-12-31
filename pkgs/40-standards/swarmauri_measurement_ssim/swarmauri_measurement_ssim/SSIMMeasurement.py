from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair
from skimage.metrics import structural_similarity


@ComponentBase.register_type(MeasurementBase, "SSIMMeasurement")
class SSIMMeasurement(ScalarMeasurementBase):
    """Measure structural similarity across RGB channels."""

    type: Literal["SSIMMeasurement"] = "SSIMMeasurement"
    unit: str = "index"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Use at least
        seven pixels per dimension."""
        a, b = rgb_pair(data)
        return structural_similarity(
            np.asarray(a), np.asarray(b), channel_axis=-1, data_range=255
        )
