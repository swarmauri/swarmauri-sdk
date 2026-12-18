from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import fsum
from swarmauri_base.measurements.information import entropy, joint


@ComponentBase.register_type(MeasurementBase, "InformationGainMeasurement")
class InformationGainMeasurement(MeasurementBase):
    """Calculate mutual information between rows and columns of a
    joint probability table in bits."""

    type: Literal["InformationGainMeasurement"] = "InformationGainMeasurement"
    unit: str = "bits"

    def evaluate(self, data):
        columns = joint(data)
        self.value = max(
            0.0,
            entropy(map(fsum, columns))
            + entropy(map(fsum, zip(*columns)))
            - entropy(v for c in columns for v in c),
        )
        return self.value
