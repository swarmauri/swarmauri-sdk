import pytest
from swarmauri_measurement_block_bootstrap import BlockBootstrapMeasurement


@pytest.mark.unit
def test_behavior():
    p = BlockBootstrapMeasurement()
    a = p.evaluate(range(6), block=2, resamples=30, residual_slope=True)
    assert a.low == a.high == a.estimate == 1
    assert p.evaluate(range(6), block=2, resamples=40) == p.evaluate(
        range(6), block=2, resamples=40
    )
    with pytest.raises(ValueError):
        p.evaluate([1], block=1)
    with pytest.raises(ValueError):
        p.evaluate([1, float("nan")], block=1)
