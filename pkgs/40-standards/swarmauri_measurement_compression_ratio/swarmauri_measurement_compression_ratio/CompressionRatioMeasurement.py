from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "CompressionRatioMeasurement")
class CompressionRatioMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Divide revised length by original length."""

    type: Literal["CompressionRatioMeasurement"] = (
        "CompressionRatioMeasurement"
    )

    unit: str = "ratio"

    def calculate(self, after: int, before: int) -> float:

        if not (
            type(after) is int
            and after > 0
            and type(before) is int
            and before > 0
        ):
            raise ValueError("Invalid compression ratio inputs")
        result = after / before
        self.update(result)
        return result

    def evaluate(self, after: int, before: int) -> float:
        return self.calculate(after, before)
