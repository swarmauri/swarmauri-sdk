import pytest
from swarmauri_evaluator_trend import TrendEvaluator


def test_direction():
    ev = TrendEvaluator()
    fit = ev.evaluate([1, -1, -5], times=[2, 3, 5], tolerance=2)
    assert (fit.direction, fit.slope, fit.intercept) == ("stable", -2, 5)
    assert fit.mann_kendall.p_value == pytest.approx(1 / 3)
    with pytest.raises(ValueError):
        ev.evaluate([0, 1], tolerance=-1)
