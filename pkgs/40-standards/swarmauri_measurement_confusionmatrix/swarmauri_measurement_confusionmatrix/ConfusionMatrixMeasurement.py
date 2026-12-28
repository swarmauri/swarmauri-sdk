from swarmauri_core.measurements.types import IConfusionMatrix
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_measurementrecords_default import ConfusionMatrix
from swarmauri_core.measurements.types import Labels
from swarmauri_base.measurements.contracts import LabelSetMeasurementBase


@ComponentBase.register_type(MeasurementBase, "ConfusionMatrixMeasurement")
class ConfusionMatrixMeasurement(LabelSetMeasurementBase):
    """Count distinct positive labels and optional true negatives
    in a declared universe."""

    type: Literal["ConfusionMatrixMeasurement"] = "ConfusionMatrixMeasurement"
    unit: str = "counts"

    def evaluate(
        self,
        predicted: Labels,
        expected: Labels,
        universe: Labels | None = None,
    ) -> IConfusionMatrix:
        p, g = set(predicted), set(expected)
        tn = None
        if universe is not None:
            u = set(universe)
            if not p | g <= u:
                raise ValueError("Unknown label")
            tn = len(u - (p | g))
        self.value = ConfusionMatrix(len(p & g), len(p - g), len(g - p), tn)
        return self.value
