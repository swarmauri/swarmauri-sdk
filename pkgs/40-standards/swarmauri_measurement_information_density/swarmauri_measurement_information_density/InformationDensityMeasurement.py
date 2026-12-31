from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "InformationDensityMeasurement")
class InformationDensityMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Count distinct relevant claims per text unit."""

    type: Literal["InformationDensityMeasurement"] = (
        "InformationDensityMeasurement"
    )

    unit: str = "claims/unit"

    def calculate(self, claims: int, units: int) -> float:

        if not (
            type(claims) is int
            and claims >= 0
            and type(units) is int
            and units > 0
        ):
            raise ValueError("Invalid information density inputs")
        result = claims / units
        self.update(result)
        return result

    def evaluate(self, claims: int, units: int) -> float:
        return self.calculate(claims, units)
