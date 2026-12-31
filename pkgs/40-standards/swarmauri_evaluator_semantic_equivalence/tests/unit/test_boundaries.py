import pytest
from swarmauri_evaluator_semantic_equivalence import (
    SemanticEquivalenceEvaluator,
)


@pytest.mark.unit
def test_boundaries():
    ev = SemanticEquivalenceEvaluator()
    assert not ev.evaluate(
        {"a": "preserved"}, required=["a"], unsupported=["invented"]
    )
    assert not ev.evaluate({"a": "contradicted"}, required=["a"])
    with pytest.raises(ValueError):
        ev.evaluate({}, required=["a"])
