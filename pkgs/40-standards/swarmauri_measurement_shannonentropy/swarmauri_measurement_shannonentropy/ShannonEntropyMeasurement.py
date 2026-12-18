from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.information import entropy


@ComponentBase.register_type(MeasurementBase, "ShannonEntropyMeasurement")
class ShannonEntropyMeasurement(MeasurementBase):
    """Calculate entropy of a probability vector in bits."""

    type: Literal["ShannonEntropyMeasurement"] = "ShannonEntropyMeasurement"
    unit: str = "bits"

    def evaluate(self, data):
        self.value = entropy(data)
        return self.value
