from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import ComparisonMeasurementBase


@ComponentBase.register_type(MeasurementBase, "DriftMeasurement")
class DriftMeasurement(ComparisonMeasurementBase):
    """Compute drift across supplied observations."""

    type: Literal["DriftMeasurement"] = "DriftMeasurement"
    adverse: ClassVar[bool] = True

    @staticmethod
    def event(current, baseline) -> bool:
        return current != baseline
