import pytest
from swarmauri_measurement_paired_bootstrap import PairedBootstrapMeasurement


@pytest.mark.unit
def test_contract():
    p = PairedBootstrapMeasurement()
    data = {"a": (4, 6), "b": (100, 102)}
    r = p.evaluate(data, seed=7, resamples=100)
    assert (r.low, r.high, r.estimate, r.n) == (2, 2, 2, 2)
    assert r == p.evaluate(data, seed=7, resamples=100)
    assert p.evaluate(data, statistic=lambda rows: len(rows)).estimate == 2
    with pytest.raises(ValueError):
        p.evaluate({"a": (False, 2)})
    with pytest.raises(ValueError):
        p.evaluate({})
    with pytest.raises(ValueError):
        p.evaluate(data, statistic=lambda rows: float("nan"))
