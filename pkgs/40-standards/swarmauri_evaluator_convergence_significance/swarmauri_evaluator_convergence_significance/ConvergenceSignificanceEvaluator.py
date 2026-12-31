from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from math import isfinite
from swarmauri_evaluator_trajectory_convergence import (
    TrajectoryConvergenceEvaluator,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "ConvergenceSignificanceEvaluator"
)
class ConvergenceSignificanceEvaluator(StructuredEvaluatorBase):
    """Test for a decreasing distance trend beyond tolerance."""

    type: Literal["ConvergenceSignificanceEvaluator"] = (
        "ConvergenceSignificanceEvaluator"
    )

    def evaluate(
        self, subject, *, times=None, tolerance=0.0, alpha=0.05, tests=1
    ) -> bool:
        if (
            type(tests) is not int
            or tests < 1
            or type(alpha) not in (int, float)
            or not isfinite(alpha)
            or not 0 < alpha < 1
        ):
            raise ValueError("Invalid test family or significance level")
        result = TrajectoryConvergenceEvaluator().evaluate(
            subject, times=times, tolerance=tolerance
        )
        return (
            result.direction == "toward"
            and result.trend.mann_kendall.p_value < alpha / tests
        )
