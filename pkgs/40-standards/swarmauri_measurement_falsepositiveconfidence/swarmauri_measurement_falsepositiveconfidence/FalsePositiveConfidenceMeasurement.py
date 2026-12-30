from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from scipy.stats import beta
from pydantic import Field
from swarmauri_base.measurements.observations import counts


@ComponentBase.register_type(
    MeasurementBase, "FalsePositiveConfidenceMeasurement"
)
class FalsePositiveConfidenceMeasurement(ScalarMeasurementBase):
    """Compute exact binomial confidence limits for false detections."""

    type: Literal["FalsePositiveConfidenceMeasurement"] = (
        "FalsePositiveConfidenceMeasurement"
    )
    unit: str = "fraction"
    alpha: float = Field(default=0.025, gt=0, lt=0.5)

    def bounds(self, hits: int, total: int) -> tuple[float, float]:
        counts(hits, total)
        lo = (
            0.0
            if not hits
            else float(beta.ppf(self.alpha, hits, total - hits + 1))
        )
        hi = (
            1.0
            if hits == total
            else float(beta.isf(self.alpha, hits + 1, total - hits))
        )
        return lo, hi

    def calculate(self, data: Any) -> float:
        """Supply (positives, distinct negatives tested). Each tail
        defaults to 0.025. Call bounds for both limits."""
        return self.bounds(*data)[1]
