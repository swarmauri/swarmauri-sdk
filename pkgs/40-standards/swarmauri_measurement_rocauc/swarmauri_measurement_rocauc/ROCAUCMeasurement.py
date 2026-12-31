from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
from scipy.stats import rankdata
from math import isfinite


@ComponentBase.register_type(MeasurementBase, "ROCAUCMeasurement")
class ROCAUCMeasurement(ScalarMeasurementBase):
    """Measure ranking performance using tie-adjusted ROC area."""

    type: Literal["ROCAUCMeasurement"] = "ROCAUCMeasurement"
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply (boolean truth, finite score) pairs from both
        classes. Higher scores indicate stronger detection."""
        rows = list(data)
        if not rows or any(
            type(t) is not bool or not isfinite(s) for t, s in rows
        ):
            raise ValueError("Expected labelled finite scores")
        pos = sum(t for t, s in rows)
        neg = len(rows) - pos
        if not pos or not neg:
            raise ValueError("Both classes are required")
        ranks = rankdata([s for t, s in rows])
        return (
            sum(r for r, (t, s) in zip(ranks, rows) if t) - pos * (pos + 1) / 2
        ) / (pos * neg)
