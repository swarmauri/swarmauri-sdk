from collections.abc import Sequence
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from math import isfinite, fsum
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "SemanticRetentionMeasurement")
class SemanticRetentionMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Measure weighted preservation of meaning."""

    type: Literal["SemanticRetentionMeasurement"] = (
        "SemanticRetentionMeasurement"
    )

    unit: str = "fraction"

    def calculate(
        self, scores: Sequence[float], weights: Sequence[float] | None = None
    ) -> float:
        if weights is None:
            weights = [1] * len(scores)
        if not (
            len(scores) > 0
            and len(scores) == len(weights)
            and all(type(s) in (float, int) and 0 <= s <= 1 for s in scores)
            and all(
                type(w) in (float, int) and isfinite(w) and w > 0
                for w in weights
            )
        ):
            raise ValueError("Invalid semantic retention inputs")
        result = fsum(s * w for s, w in zip(scores, weights)) / fsum(weights)
        self.update(result)
        return result

    def evaluate(
        self, scores: Sequence[float], weights: Sequence[float] | None = None
    ) -> float:
        return self.calculate(scores, weights)
