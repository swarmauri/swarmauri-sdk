from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import flags


@ComponentBase.register_type(MeasurementBase, "AcceptanceRateMeasurement")
class AcceptanceRateMeasurement(ScalarMeasurementBase):
    """Return the fraction meeting the criterion."""

    type: Literal["AcceptanceRateMeasurement"] = "AcceptanceRateMeasurement"
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Pass the booleans produced by applying the same policy to
        each observation."""
        values = flags(data)
        return sum(values) / len(values)
