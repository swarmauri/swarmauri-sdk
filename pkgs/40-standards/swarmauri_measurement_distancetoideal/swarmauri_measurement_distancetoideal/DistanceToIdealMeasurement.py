from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import dist, isfinite
from pydantic import Field
from swarmauri_core.measurements.types import Distribution, VectorDistance
from swarmauri_base.measurements.contracts import IdealMeasurementBase


@ComponentBase.register_type(MeasurementBase, "DistanceToIdealMeasurement")
class DistanceToIdealMeasurement(IdealMeasurementBase):
    """Measure distance to an explicit ideal using Euclidean
    distance or a supplied pairwise provider."""

    type: Literal["DistanceToIdealMeasurement"] = "DistanceToIdealMeasurement"
    unit: str = "distance"
    ideal: tuple[float, ...] = Field(min_length=1)

    def evaluate(
        self, observed: Distribution, metric: VectorDistance | None = None
    ) -> float:
        x = tuple(observed)
        if len(x) != len(self.ideal) or not all(map(isfinite, x + self.ideal)):
            raise ValueError("Expected aligned finite coordinates")
        value = (
            dist(x, self.ideal)
            if metric is None
            else metric.evaluate(x, self.ideal)
        )
        if not isfinite(value) or value < 0:
            raise ValueError("Invalid distance")
        self.value = value
        return value
