from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import fsum
from swarmauri_base.measurements.information import entropy, joint
from swarmauri_core.measurements.types import JointDistribution
from swarmauri_base.measurements.contracts import (
    JointDistributionMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "ConditionalEntropyMeasurement")
class ConditionalEntropyMeasurement(JointDistributionMeasurementBase):
    """Calculate conditional entropy of rows given columns of a
    joint probability table in bits."""

    type: Literal["ConditionalEntropyMeasurement"] = (
        "ConditionalEntropyMeasurement"
    )
    unit: str = "bits"

    def evaluate(self, data: JointDistribution) -> float:
        self.value = fsum(
            sum(c) * entropy(v / sum(c) for v in c)
            for c in joint(data)
            if sum(c)
        )
        return self.value
