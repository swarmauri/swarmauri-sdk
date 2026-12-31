import pytest
from swarmauri_evaluator_reference_panel import ReferencePanelEvaluator


@pytest.mark.unit
def test_contract():
    p = ReferencePanelEvaluator()
    refs = {
        "a": dict(
            target="wait",
            verbose="you should wait",
            conventional="please wait",
            overcompressed="w",
        )
    }

    def panel(unit):
        return p.evaluate(
            refs, revision="v1", unit=unit, rubric="exact", split="test"
        )

    a, b = panel("words"), panel("tokens")
    assert a.fingerprint != b.fingerprint
    assert a.validate(refs, a.fingerprint)
    with pytest.raises(ValueError):
        a.validate(refs, b.fingerprint)
    with pytest.raises(ValueError):
        a.require_disjoint(b)
    refs["a"]["target"] = "changed"
    assert a.fingerprint != panel("words").fingerprint
    with pytest.raises(ValueError):
        a.validate({}, a.fingerprint)
