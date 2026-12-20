from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.contracts import VectorPairwiseMeasurementBase
from swarmauri_core.measurements.types import RealVector
from math import isfinite


@ComponentBase.register_type(MeasurementBase, "MaxDeviationMeasurement")
class MaxDeviationMeasurement(VectorPairwiseMeasurementBase):
    """Measure maximum absolute deviation across aligned finite
    coordinates."""

    type: Literal["MaxDeviationMeasurement"] = "MaxDeviationMeasurement"
    unit: str = "distance"

    def evaluate(self, left: RealVector, right: RealVector) -> float:
        if not left or any(not isfinite(x) for x in (*left, *right)):
            raise ValueError("Require finite coordinates")
        return max(abs(a - b) for a, b in zip(left, right, strict=True))
