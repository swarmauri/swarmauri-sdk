from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from dataclasses import dataclass
from math import isfinite
from swarmauri_measurement_theil_sen_slope import TheilSenSlopeMeasurement
from swarmauri_measurement_theil_sen_intercept import (
    TheilSenInterceptMeasurement,
)
from swarmauri_measurement_mann_kendall import (
    MannKendallMeasurement,
    MannKendallResult,
)


@dataclass(frozen=True)
class TrendResult:
    slope: float
    intercept: float
    direction: str
    mann_kendall: MannKendallResult


@ComponentBase.register_type(StructuredEvaluatorBase, "TrendEvaluator")
class TrendEvaluator(StructuredEvaluatorBase):
    """Fit a robust line and test monotonic association."""

    type: Literal["TrendEvaluator"] = "TrendEvaluator"

    def evaluate(
        self, subject, *, times=None, tolerance=0.0, method="joint"
    ) -> TrendResult:
        if (
            type(tolerance) not in (int, float)
            or not isfinite(tolerance)
            or tolerance < 0
        ):
            raise ValueError("Expected finite nonnegative tolerance")
        ys = tuple(subject)
        ts = tuple(range(len(ys))) if times is None else tuple(times)
        slope = TheilSenSlopeMeasurement().evaluate(ts, ys)
        intercept = TheilSenInterceptMeasurement(method=method).evaluate(
            ts, ys, slope=slope
        )
        direction = (
            "stable"
            if abs(slope) <= tolerance
            else "increasing"
            if slope > 0
            else "decreasing"
        )
        test = MannKendallMeasurement().test(ys)
        return TrendResult(slope, intercept, direction, test)
