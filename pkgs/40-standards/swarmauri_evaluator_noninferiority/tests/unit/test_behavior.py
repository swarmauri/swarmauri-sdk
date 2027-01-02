import pytest
from swarmauri_evaluator_noninferiority import NoninferiorityEvaluator


@pytest.mark.unit
def test_contract():
    p = NoninferiorityEvaluator()
    for pair, status in [
        ((True, False), "fail"),
        ((False, True), "pass"),
        ((True, True), "inconclusive"),
    ]:
        d = p.evaluate({i: pair for i in range(24)}, margin=0.05)
        assert d.status == status
        assert d.lower <= d.difference <= d.upper
    assert d.lower == pytest.approx(0.025 ** (1 / 24) - 1)
    assert (
        p.evaluate({i: (True, True) for i in range(100)}, margin=0.05).status
        == "pass"
    )
    with pytest.raises(ValueError):
        p.evaluate({"a": (True, None)}, margin=0.05)
    with pytest.raises(ValueError):
        p.evaluate({"a": (True, True)}, margin=-0.2)
