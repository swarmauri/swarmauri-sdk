from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "FillerRatioMeasurement")
class FillerRatioMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Measure the fraction of avoidable text units."""

    type: Literal["FillerRatioMeasurement"] = "FillerRatioMeasurement"

    unit: str = "fraction"

    def calculate(self, filler: int, units: int) -> float:

        if not (
            type(filler) is int
            and type(units) is int
            and units > 0
            and 0 <= filler <= units
        ):
            raise ValueError("Invalid filler ratio inputs")
        result = filler / units
        self.update(result)
        return result

    def evaluate(self, filler: int, units: int) -> float:
        return self.calculate(filler, units)
