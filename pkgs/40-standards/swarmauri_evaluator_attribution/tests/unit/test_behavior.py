import pytest
from swarmauri_evaluator_attribution import AttributionEvaluator


@pytest.mark.unit
def test_conflict():
    p = AttributionEvaluator()
    assert (
        p.evaluate('Lee said "ready"', speaker="May", quote="ready")
        == "contradicted"
    )
