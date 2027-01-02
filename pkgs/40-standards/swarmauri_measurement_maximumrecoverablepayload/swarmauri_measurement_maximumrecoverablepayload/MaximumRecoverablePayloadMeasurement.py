from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from pydantic import Field


@ComponentBase.register_type(
    MeasurementBase, "MaximumRecoverablePayloadMeasurement"
)
class MaximumRecoverablePayloadMeasurement(ScalarMeasurementBase):
    """Find the largest tested bit length meeting a recovery threshold."""

    type: Literal["MaximumRecoverablePayloadMeasurement"] = (
        "MaximumRecoverablePayloadMeasurement"
    )
    unit: str = "bits"
    minimum: float = Field(default=1, gt=0, le=1)

    def calculate(self, data: Any) -> float:
        """Pass (bits, exact match) trials. The result is limited to
        tested sizes and returns zero if none passed."""
        groups = {}
        for size, success in data:
            if type(size) is not int or size <= 0 or type(success) is not bool:
                raise ValueError("Expected positive bits and a boolean")
            groups.setdefault(size, []).append(success)
        if not groups:
            raise ValueError("No trials")
        return max(
            (
                size
                for size, ok in groups.items()
                if sum(ok) / len(ok) >= self.minimum
            ),
            default=0,
        )
