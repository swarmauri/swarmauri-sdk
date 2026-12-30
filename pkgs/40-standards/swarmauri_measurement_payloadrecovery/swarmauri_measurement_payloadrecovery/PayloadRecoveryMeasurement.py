from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import trials


@ComponentBase.register_type(MeasurementBase, "PayloadRecoveryMeasurement")
class PayloadRecoveryMeasurement(ScalarMeasurementBase):
    """Measure exact ID recovery across marked trials."""

    type: Literal["PayloadRecoveryMeasurement"] = "PayloadRecoveryMeasurement"
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply nonempty (expected bytes, recovered bytes or None)
        pairs. Missing IDs count as misses."""
        rows = trials(data)
        return sum(ref == got for ref, got in rows) / len(rows)
