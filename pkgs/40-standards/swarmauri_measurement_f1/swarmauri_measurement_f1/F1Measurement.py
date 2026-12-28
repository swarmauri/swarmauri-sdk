from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.classification import ConfusionMatrix
from swarmauri_base.measurements.contracts import (
    ConfusionMatrixMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "F1Measurement")
class F1Measurement(ConfusionMatrixMeasurementBase):
    """Calculate the harmonic mean of precision and recall from
    counts."""

    type: Literal["F1Measurement"] = "F1Measurement"
    unit: str = "fraction"

    def evaluate(self, matrix: ConfusionMatrix) -> float | None:
        tp = matrix.true_positive
        total = 2 * tp + matrix.false_negative + matrix.false_positive
        self.value = 2 * tp / total if total else None
        return self.value
