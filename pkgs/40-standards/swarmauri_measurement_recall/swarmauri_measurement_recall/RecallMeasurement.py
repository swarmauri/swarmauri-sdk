from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.classification import ConfusionMatrix


@ComponentBase.register_type(MeasurementBase, "RecallMeasurement")
class RecallMeasurement(MeasurementBase):
    """Measure the fraction of required labels identified."""

    type: Literal["RecallMeasurement"] = "RecallMeasurement"
    unit: str = "fraction"

    def evaluate(self, matrix: ConfusionMatrix):
        tp = matrix.true_positive
        total = tp + matrix.false_negative
        self.value = tp / total if total else None
        return self.value
