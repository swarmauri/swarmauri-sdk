import pytest
from swarmauri_evaluator_reader_comprehension import (
    ReaderComprehensionEvaluator,
)


@pytest.mark.unit
def test_contract():
    p = ReaderComprehensionEvaluator()
    assert p.evaluate({}).status == "unmeasured"
    improved = ((0, False, 12), (1, True, 9))
    data = {
        ("a", "1"): improved,
        ("a", "2"): improved,
        ("b", "1"): ((1, True, 8), (1, True, 8)),
    }
    r = p.evaluate(data, resamples=100)
    assert r.pairs == 3 and r.readers == 2
    assert r.changes["accuracy"].estimate == 0.5
    assert r.changes["success"].n == 2
    assert r.changes["seconds"].estimate == -1.5
    with pytest.raises(ValueError):
        p.evaluate({("a", "1"): ((1, True, -1), (1, True, 1))})
