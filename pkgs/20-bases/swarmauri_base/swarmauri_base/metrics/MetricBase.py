from typing import Literal
from swarmauri_core.metrics.IMetric import IMetric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import (
    DistanceCompatibilityMixin,
    _MeasurementComponent,
)


@ComponentBase.register_model()
class MetricBase(DistanceCompatibilityMixin, IMetric, _MeasurementComponent):
    """Implement evaluate for new providers. Existing distance methods work."""

    resource: str | None = ResourceTypes.METRIC.value
    type: Literal["MetricBase"] = "MetricBase"

    def check_triangle_inequality(self, x, y, z):
        return self.evaluate(x, z) <= self.evaluate(x, y) + self.evaluate(y, z)
