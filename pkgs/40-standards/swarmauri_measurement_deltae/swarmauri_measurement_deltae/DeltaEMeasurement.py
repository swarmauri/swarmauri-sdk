from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair
from skimage.color import deltaE_ciede2000, rgb2lab


@ComponentBase.register_type(MeasurementBase, "DeltaEMeasurement")
class DeltaEMeasurement(ScalarMeasurementBase):
    """Compute mean CIEDE2000 color difference in CIELAB."""

    type: Literal["DeltaEMeasurement"] = "DeltaEMeasurement"
    unit: str = "CIEDE2000"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Assume sRGB
        under D65."""
        a, b = rgb_pair(data)
        return np.mean(
            deltaE_ciede2000(rgb2lab(np.asarray(a)), rgb2lab(np.asarray(b)))
        )
