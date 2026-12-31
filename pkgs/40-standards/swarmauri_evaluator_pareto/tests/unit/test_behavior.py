import pytest
from swarmauri_evaluator_pareto import ParetoEvaluator


@pytest.mark.unit
def test_behavior():
    p = ParetoEvaluator()

    values = {"a": [2, 1], "b": [3, 2], "c": [3, 1], "d": [2, 1], "e": [0, 9]}
    r = p.evaluate(
        values,
        directions=["min", "max"],
        eligible={k: k != "e" for k in values},
    )
    assert r.members == ("a", "b", "d")
    assert r.dominated_by["c"] == ("a", "b", "d")
    assert r.excluded == ("e",)
    assert (
        p.evaluate(
            {"x": [1]}, directions=["max"], eligible={"x": False}
        ).members
        == ()
    )
    with pytest.raises(ValueError):
        p.evaluate(values, directions=["min"])
