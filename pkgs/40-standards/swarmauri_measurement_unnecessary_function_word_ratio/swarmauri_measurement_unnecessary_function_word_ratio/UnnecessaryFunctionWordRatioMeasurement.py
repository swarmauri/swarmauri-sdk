from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from swarmauri_measurement_filler_ratio import FillerRatioMeasurement


@ComponentBase.register_type(
    MeasurementBase, "UnnecessaryFunctionWordRatioMeasurement"
)
class UnnecessaryFunctionWordRatioMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure unnecessary function words per text unit."""

    type: Literal["UnnecessaryFunctionWordRatioMeasurement"] = (
        "UnnecessaryFunctionWordRatioMeasurement"
    )

    unit: str = "fraction"

    def calculate(self, positions, units: int) -> float:
        indices = tuple(positions)
        if (
            type(units) is not int
            or any(type(i) is not int or not 0 <= i < units for i in indices)
            or len(set(indices)) != len(indices)
        ):
            raise ValueError(
                "Expected unique token positions within the draft"
            )
        result = FillerRatioMeasurement().evaluate(len(indices), units)
        self.update(result)
        return result

    def evaluate(self, positions, units: int) -> float:
        return self.calculate(positions, units)
