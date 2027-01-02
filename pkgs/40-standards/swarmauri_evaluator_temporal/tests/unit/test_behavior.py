import pytest
from swarmauri_evaluator_temporal import TemporalEvaluator


@pytest.mark.unit
def test_conflict():
    p = TemporalEvaluator()
    assert (
        p.evaluate(
            "Within 24 hours",
            hours=24,
            direction="before",
            event="arrival",
            bound="min",
        )
        == "contradicted"
    )
