from typing import Literal, ClassVar
from math import isfinite
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "FreshnessMeasurement")
class FreshnessMeasurement(FractionMeasurementBase):
    """Compute freshness across supplied observations."""

    type: Literal["FreshnessMeasurement"] = "FreshnessMeasurement"
    adverse: ClassVar[bool] = False

    @staticmethod
    def event(age_seconds, max_seconds) -> bool:
        for value in (age_seconds, max_seconds):
            if (
                type(value) not in (int, float)
                or not isfinite(value)
                or value < 0
            ):
                raise ValueError("Expected finite nonnegative seconds")
        return age_seconds <= max_seconds
