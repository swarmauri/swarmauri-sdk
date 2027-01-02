import pytest
from swarmauri_evaluator_cross_model_robustness import (
    CrossModelRobustnessEvaluator,
)


@pytest.mark.unit
def test_boundaries():
    ev = CrossModelRobustnessEvaluator()
    assert ev.evaluate(
        {"a": 1, "b": 0.5}, baseline={"a": 0, "b": 1}
    ).regressions == ("b",)
    with pytest.raises(ValueError):
        ev.evaluate({"a": 1}, baseline={"b": 1})
