from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import (
    DistributionPairwiseMeasurementBase,
)
from swarmauri_core.measurements.types import ProbabilityVector
from swarmauri_base.measurements.information import probabilities


@ComponentBase.register_type(MeasurementBase, "ProbabilityOverlapMeasurement")
class ProbabilityOverlapMeasurement(DistributionPairwiseMeasurementBase):
    """Measure common mass between aligned probability vectors."""

    type: Literal["ProbabilityOverlapMeasurement"] = (
        "ProbabilityOverlapMeasurement"
    )
    unit: str = "fraction"

    def evaluate(
        self, left: ProbabilityVector, right: ProbabilityVector
    ) -> float:
        left, right = probabilities(left), probabilities(right)
        return sum(min(a, b) for a, b in zip(left, right, strict=True))
