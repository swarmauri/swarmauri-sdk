from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import BinaryVectorMeasurementBase
from swarmauri_core.measurements.types import BinaryVector


@ComponentBase.register_type(MeasurementBase, "PrevalenceMeasurement")
class PrevalenceMeasurement(BinaryVectorMeasurementBase):
    """Measure the fraction of true coordinates in a binary vector."""

    type: Literal["PrevalenceMeasurement"] = "PrevalenceMeasurement"
    unit: str = "fraction"

    def evaluate(self, value: BinaryVector) -> float:
        if not value or any(type(x) is not bool for x in value):
            raise ValueError("Require nonempty Boolean coordinates")
        return sum(value) / len(value)
