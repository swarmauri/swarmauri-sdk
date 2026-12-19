from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.FractionMeasurementBase import (
    FractionMeasurementBase,
)
from swarmauri_base.measurements.contracts import FlagsMeasurementBase


@ComponentBase.register_type(MeasurementBase, "CoverageMeasurement")
class CoverageMeasurement(FlagsMeasurementBase):
    """Compute coverage across supplied observations."""

    type: Literal["CoverageMeasurement"] = "CoverageMeasurement"
    adverse: ClassVar[bool] = False

    @staticmethod
    def event(exercised) -> bool:
        return FractionMeasurementBase.flag(exercised)
