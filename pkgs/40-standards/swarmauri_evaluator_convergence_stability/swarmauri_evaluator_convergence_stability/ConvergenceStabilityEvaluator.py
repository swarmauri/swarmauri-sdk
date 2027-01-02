from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.measurements.observations import numbers

from swarmauri_measurement_equivalence import EquivalenceMeasurement
from swarmauri_measurement_theil_sen_slope import TheilSenSlopeMeasurement


@ComponentBase.register_type(
    StructuredEvaluatorBase, "ConvergenceStabilityEvaluator"
)
class ConvergenceStabilityEvaluator(StructuredEvaluatorBase):
    """Classify target attainment and stability of a distance sequence."""

    type: Literal["ConvergenceStabilityEvaluator"] = (
        "ConvergenceStabilityEvaluator"
    )

    def evaluate(self, subject, *, target, tolerance, interval, guards=True):
        values = numbers(subject, low=0)
        limit = numbers([target], low=0)[0]
        if type(guards) is not bool:
            raise ValueError("Expected boolean guards")
        slope = TheilSenSlopeMeasurement().evaluate(range(len(values)), values)
        lo, hi = numbers(interval)
        stable = EquivalenceMeasurement().evaluate((lo, hi), margin=tolerance)
        if not guards:
            return "guard_failed"
        if stable and abs(slope) < tolerance:
            return "converged" if max(values) <= limit else "stalled"
        if hi < 0 and slope < 0:
            return "improving"
        if lo > 0 and slope > 0:
            return "regressing"
        return "inconclusive"
