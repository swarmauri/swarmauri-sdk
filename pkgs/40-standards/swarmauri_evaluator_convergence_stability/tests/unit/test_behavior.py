import pytest
from swarmauri_evaluator_convergence_stability import (
    ConvergenceStabilityEvaluator,
)


@pytest.mark.unit
def test_behavior():
    p = ConvergenceStabilityEvaluator()
    kw = dict(target=0.05, tolerance=0.01)
    assert p.evaluate([0.3] * 5, interval=(0, 0), **kw) == "stalled"
    assert (
        p.evaluate([0.01] * 4, interval=(0, 0), guards=False, **kw)
        == "guard_failed"
    )
    assert p.evaluate([0.1, 0.2], interval=(0.05, 0.2), **kw) == "regressing"
    assert (
        p.evaluate([0.2, 0.1], interval=(-0.15, 0.01), **kw) == "inconclusive"
    )
    with pytest.raises(ValueError):
        p.evaluate([0.3, -0.1], interval=(0, 0), **kw)
