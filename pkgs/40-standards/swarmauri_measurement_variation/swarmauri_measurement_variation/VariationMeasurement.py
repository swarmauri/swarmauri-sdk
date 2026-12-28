from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import (
    DistributionComparisonMeasurementBase,
)
from swarmauri_core.measurements.types import ProbabilityVector
from swarmauri_base.measurements.information import probabilities


@ComponentBase.register_type(MeasurementBase, "VariationMeasurement")
class VariationMeasurement(DistributionComparisonMeasurementBase):
    """Measure total variation between aligned probability vectors."""

    type: Literal["VariationMeasurement"] = "VariationMeasurement"
    unit: str = "fraction"

    def evaluate(
        self, left: ProbabilityVector, right: ProbabilityVector
    ) -> float:
        left, right = probabilities(left), probabilities(right)
        return sum(abs(a - b) for a, b in zip(left, right, strict=True)) / 2
