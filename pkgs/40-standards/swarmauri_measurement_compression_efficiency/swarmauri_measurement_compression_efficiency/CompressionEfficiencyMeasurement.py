from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(
    MeasurementBase, "CompressionEfficiencyMeasurement"
)
class CompressionEfficiencyMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Divide semantic retention by compression ratio."""

    type: Literal["CompressionEfficiencyMeasurement"] = (
        "CompressionEfficiencyMeasurement"
    )

    unit: str = "ratio"

    def calculate(self, retention: float, ratio: float) -> float:

        if not (
            all(
                type(x) in (int, float) and isfinite(x)
                for x in (retention, ratio)
            )
            and 0 <= retention <= 1
            and ratio > 0
        ):
            raise ValueError("Invalid compression efficiency inputs")
        result = retention / ratio
        self.update(result)
        return result

    def evaluate(self, retention: float, ratio: float) -> float:
        return self.calculate(retention, ratio)
