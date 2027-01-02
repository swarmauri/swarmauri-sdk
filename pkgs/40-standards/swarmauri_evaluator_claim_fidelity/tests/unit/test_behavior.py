import pytest
from swarmauri_evaluator_claim_fidelity import ClaimFidelityEvaluator


@pytest.mark.unit
def test_contract():
    p = ClaimFidelityEvaluator()
    r = p.evaluate(
        {
            "a": "omitted",
            "b": "preserved",
            "c": "contradicted",
            "d": "unknown",
        },
        required=["b", "a", "c", "d"],
        weights=[3, 1, 1, 1],
    )
    assert r.retention == 0.5 and not r.passed
    assert r.unknown == ("d",) and r.contradicted == ("c",)
    assert not p.evaluate({"a": "preserved"}, unsupported=["new fact"]).passed
    with pytest.raises(ValueError):
        p.evaluate({"a": "preserved"}, required=["a", "b"])
    with pytest.raises(ValueError):
        p.evaluate({"a": "maybe"})
