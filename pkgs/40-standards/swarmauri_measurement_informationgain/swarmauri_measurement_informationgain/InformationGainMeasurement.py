from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import fsum
from swarmauri_base.measurements.information import entropy, joint
from swarmauri_core.measurements.types import JointDistribution
from swarmauri_base.measurements.contracts import (
    JointDistributionMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "InformationGainMeasurement")
class InformationGainMeasurement(JointDistributionMeasurementBase):
    """Calculate mutual information between rows and columns of a
    joint probability table in bits."""

    type: Literal["InformationGainMeasurement"] = "InformationGainMeasurement"
    unit: str = "bits"

    def evaluate(self, data: JointDistribution) -> float:
        columns = joint(data)
        self.value = max(
            0.0,
            entropy(map(fsum, columns))
            + entropy(map(fsum, zip(*columns)))
            - entropy(v for c in columns for v in c),
        )
        return self.value
