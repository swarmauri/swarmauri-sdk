import pytest
from swarmauri_evaluator_trajectory_convergence import (
    TrajectoryConvergenceEvaluator,
)


def test_fit():
    r = TrajectoryConvergenceEvaluator().evaluate([8, 6, 2], times=[1, 2, 4])
    assert r.direction == "toward" and r.trend.direction == "decreasing"
    assert r.slope == r.trend.slope == -2
    assert (
        r.trend.intercept == 10
        and r.trend.mann_kendall.p_value == pytest.approx(1 / 3)
    )
