from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import flags


@ComponentBase.register_type(MeasurementBase, "FailureCountMeasurement")
class FailureCountMeasurement(ScalarMeasurementBase):
    """Count unsuccessful boolean observations."""

    type: Literal["FailureCountMeasurement"] = "FailureCountMeasurement"
    unit: str = "count"

    def calculate(self, data: Any) -> float:
        """Supply a nonempty sequence of explicit booleans."""
        return sum(not x for x in flags(data))
