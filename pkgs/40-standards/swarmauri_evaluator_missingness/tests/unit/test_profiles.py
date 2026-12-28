from math import log
import pytest
from swarmauri_evaluator_missingness import (
    MissingnessEvaluator,
    WorkEvaluationRequest,
    DataEvaluationRequest,
)


@pytest.mark.unit
def test_claims_and_redundancy():
    result = MissingnessEvaluator().evaluate_detailed(
        WorkEvaluationRequest(steps={"a", "b"}, completed={"a"})
    )
    assert result["source"] == "claims"
    assert result["new_gaps"] == ["step:b"]
    assert result["report"]["js_divergence_nats"] == pytest.approx(log(2) / 2)


@pytest.mark.unit
def test_duplicate_fields():
    with pytest.raises(ValueError):
        MissingnessEvaluator().evaluate(
            DataEvaluationRequest(data={"a": 1}, fields=("a", "a"))
        )
