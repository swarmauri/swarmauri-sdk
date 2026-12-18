from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)
from swarmauri_base.measurements.contracts import FlagsMeasurementBase


@ComponentBase.register_type(MeasurementBase, "ConformanceMeasurement")
class ConformanceMeasurement(FlagsMeasurementBase):
    """Compute conformance across supplied observations."""

    type: Literal["ConformanceMeasurement"] = "ConformanceMeasurement"
    adverse: ClassVar[bool] = False

    @staticmethod
    def event(compliant) -> bool:
        return FractionMeasurementBase.flag(compliant)
