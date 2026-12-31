import pytest
from swarmauri_evaluator_trajectory_convergence import (
    TrajectoryConvergenceEvaluator,
)


@pytest.mark.unit
def test_behavior():
    p = TrajectoryConvergenceEvaluator()

    r = p.evaluate([10, 6, 4], times=[0, 2, 6])
    assert r.velocities == (2, 0.5)
    assert r.accelerations == (-0.5,)
    assert r.slope == -1
    assert r.relative == (0, 0.4, 0.6)
    assert p.evaluate([0, 1]).relative == (None, None)
    r = p.trajectory([[2], [-3], [-3], [0], [1]], [0])
    assert r.alignments == (1, None, 1, None)
    assert r.velocities[0] < 0
    with pytest.raises(ValueError):
        p.evaluate([1, 2], times=[1, 1])
    with pytest.raises(ValueError):
        p.evaluate([0, float("nan")])
