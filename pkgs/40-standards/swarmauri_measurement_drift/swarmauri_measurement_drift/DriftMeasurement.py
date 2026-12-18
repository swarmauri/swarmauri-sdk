from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "DriftMeasurement")
class DriftMeasurement(FractionMeasurementBase):
    """Compute drift across supplied observations."""

    type: Literal["DriftMeasurement"] = "DriftMeasurement"
    adverse: ClassVar[bool] = True

    @staticmethod
    def event(current, baseline) -> bool:
        return current != baseline
