from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from swarmauri_base.measurements.observations import numbers


@ComponentBase.register_type(MeasurementBase, "OpacityConsistencyMeasurement")
class OpacityConsistencyMeasurement(ScalarMeasurementBase):
    """Measure agreement between target and observed alpha levels."""

    type: Literal["OpacityConsistencyMeasurement"] = (
        "OpacityConsistencyMeasurement"
    )
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Pass pairs of target and effective alpha in [0, 1]. Score is
        one minus mean absolute error."""
        errors = []
        for target, observed in data:
            a, b = numbers((target, observed), low=0, high=1)
            errors.append(abs(a - b))
        if not errors:
            raise ValueError("No alpha samples")
        return 1 - sum(errors) / len(errors)
