from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "CorrectnessMeasurement")
class CorrectnessMeasurement(FractionMeasurementBase):
    """Compute correctness across supplied observations."""

    type: Literal["CorrectnessMeasurement"] = "CorrectnessMeasurement"
    adverse: ClassVar[bool] = False

    @staticmethod
    def event(actual, expected) -> bool:
        return actual == expected
