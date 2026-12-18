from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.classification import ConfusionMatrix


@ComponentBase.register_type(MeasurementBase, "ConfusionMatrixMeasurement")
class ConfusionMatrixMeasurement(MeasurementBase):
    """Count distinct positive labels and optional true negatives
    in a declared universe."""

    type: Literal["ConfusionMatrixMeasurement"] = "ConfusionMatrixMeasurement"
    unit: str = "counts"

    def evaluate(self, predicted, expected, universe=None):
        p, g = set(predicted), set(expected)
        tn = None
        if universe is not None:
            u = set(universe)
            if not p | g <= u:
                raise ValueError("Unknown label")
            tn = len(u - (p | g))
        self.value = ConfusionMatrix(len(p & g), len(p - g), len(g - p), tn)
        return self.value
