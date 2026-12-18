from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.classification import ConfusionMatrix


@ComponentBase.register_type(MeasurementBase, "PrecisionMeasurement")
class PrecisionMeasurement(MeasurementBase):
    """Measure the fraction of reported labels that are correct."""

    type: Literal["PrecisionMeasurement"] = "PrecisionMeasurement"
    unit: str = "fraction"

    def evaluate(self, matrix: ConfusionMatrix):
        tp = matrix.true_positive
        total = tp + matrix.false_positive
        self.value = tp / total if total else None
        return self.value
