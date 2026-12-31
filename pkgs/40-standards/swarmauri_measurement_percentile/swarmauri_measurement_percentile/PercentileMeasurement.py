from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from pydantic import Field
from swarmauri_base.measurements.observations import numbers


@ComponentBase.register_type(MeasurementBase, "PercentileMeasurement")
class PercentileMeasurement(ScalarMeasurementBase):
    """Measure a linearly interpolated percentile."""

    type: Literal["PercentileMeasurement"] = "PercentileMeasurement"
    unit: str = "input units"
    percentile: float = Field(default=50, ge=0, le=100)

    def calculate(self, data: Any) -> float:
        """Supply a nonempty numeric sample and configure percentile in
        the range 0 through 100. The default is the median."""
        return np.percentile(numbers(data), self.percentile)
