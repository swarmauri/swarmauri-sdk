from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import ComparisonMeasurementBase


@ComponentBase.register_type(MeasurementBase, "ConsistencyMeasurement")
class ConsistencyMeasurement(ComparisonMeasurementBase):
    """Compute consistency across supplied observations."""

    type: Literal["ConsistencyMeasurement"] = "ConsistencyMeasurement"
    adverse: ClassVar[bool] = False

    @staticmethod
    def event(left, right) -> bool:
        return left == right
