from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import flags


@ComponentBase.register_type(MeasurementBase, "SuccessCountMeasurement")
class SuccessCountMeasurement(ScalarMeasurementBase):
    """Count successful boolean observations."""

    type: Literal["SuccessCountMeasurement"] = "SuccessCountMeasurement"
    unit: str = "count"

    def calculate(self, data: Any) -> float:
        """Supply a nonempty sequence of explicit booleans."""
        return sum(flags(data))
