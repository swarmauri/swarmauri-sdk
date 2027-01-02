import pytest
from swarmauri_evaluator_semantic_retention import SemanticRetentionEvaluator


@pytest.mark.unit
def test_policy_threshold():
    evaluator = SemanticRetentionEvaluator()
    assert evaluator.evaluate(([1, 0],), minimum=0.5) == (0.5, True)
    assert evaluator.evaluate(([1, 0],), minimum=0.6) == (0.5, False)
    with pytest.raises(ValueError):
        evaluator.evaluate(([1, 0],), minimum=float("nan"))
