import pytest
from swarmauri_optimizer_pareto_archive import ParetoArchiveOptimizer
from swarmauri_evaluator_pareto import ParetoEvaluator

pytestmark = pytest.mark.unit


def test_online_matches_batch():
    rows = {
        "a": (1, 2),
        "b": (2, 3),
        "tie": (2, 3),
        "dom": (2, 1),
        "bad": (0, 4),
        "blocked": (5, 0),
    }
    flags = {k: k != "blocked" for k in rows}
    result = ParetoArchiveOptimizer().evaluate(
        rows, directions=("max", "min"), eligible=flags
    )
    prefix = {}
    for k, v in rows.items():
        prefix[k] = v
        assert (
            result.history[k]
            == ParetoEvaluator()
            .evaluate(
                prefix,
                directions=("max", "min"),
                eligible={i: flags[i] for i in prefix},
            )
            .members
        )
    assert result.history["tie"] == ("a", "b", "tie")
    assert list(result.members) == ["dom"]


def test_empty_and_infeasible():
    m = ParetoArchiveOptimizer()
    assert (
        m.evaluate(
            {"x": (1,)}, directions=("max",), eligible={"x": False}
        ).members
        == {}
    )
    with pytest.raises(ValueError):
        m.evaluate({}, directions=("max",))
    with pytest.raises(ValueError):
        m.evaluate({"x": (1,)}, directions=("max", "min"))
