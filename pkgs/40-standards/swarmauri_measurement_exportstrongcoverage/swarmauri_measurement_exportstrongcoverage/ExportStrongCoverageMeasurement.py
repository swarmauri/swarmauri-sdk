from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from swarmauri_base.measurements.observations import rgb_pair


@ComponentBase.register_type(
    MeasurementBase, "ExportStrongCoverageMeasurement"
)
class ExportStrongCoverageMeasurement(ScalarMeasurementBase):
    """Measure strong overlay coverage after matched export."""

    type: Literal["ExportStrongCoverageMeasurement"] = (
        "ExportStrongCoverageMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Apply the
        same export pipeline to both inputs before
        comparing."""
        a, b = rgb_pair(data)
        return np.mean(
            np.abs(np.asarray(a, dtype=np.int16) - np.asarray(b)).max(axis=2)
            >= 16
        )
