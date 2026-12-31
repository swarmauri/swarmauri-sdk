import pytest
from swarmauri_evaluator_semantic_dependency import SemanticDependencyEvaluator

pytestmark = pytest.mark.unit


def test_chain():
    result = SemanticDependencyEvaluator().evaluate(
        {"time": True, "event": True, "actor": False, "price": True},
        requires={"time": ["event"], "event": ["actor"]},
    )
    assert set(result.omitted) == {"time", "event", "actor"}
    assert result.retention == 0.25


@pytest.mark.parametrize(
    "deps",
    [
        {"x": ["x"]},
        {"x": ["y"], "y": ["x"]},
        {"x": ["z"]},
        {"z": []},
        {"x": "y"},
    ],
)
def test_invalid(deps):
    with pytest.raises(ValueError):
        SemanticDependencyEvaluator().evaluate(
            {"x": False, "y": True}, requires=deps
        )
