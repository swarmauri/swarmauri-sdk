from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import SetComparisonMeasurementBase


@ComponentBase.register_type(MeasurementBase, "SetOverlapMeasurement")
class SetOverlapMeasurement(SetComparisonMeasurementBase):
    """Measure intersection over union for two sets of labels."""

    type: Literal["SetOverlapMeasurement"] = "SetOverlapMeasurement"
    unit: str = "fraction"

    def evaluate(self, left: frozenset[str], right: frozenset[str]) -> float:
        if not all(
            isinstance(s, frozenset) and all(isinstance(v, str) for v in s)
            for s in (left, right)
        ):
            raise ValueError("Require frozen label sets")
        return len(left & right) / len(left | right) if left or right else 1.0
