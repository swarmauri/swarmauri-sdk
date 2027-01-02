import pytest
from swarmauri_measurement_equivalence import EquivalenceMeasurement


@pytest.mark.unit
def test_behavior():
    p = EquivalenceMeasurement()
    assert not p.evaluate((-0.1, 0.09), margin=0.1)
    assert not p.evaluate((-0.01, 0.1), margin=0.1)
    with pytest.raises(ValueError):
        p.evaluate((1, 0), margin=0.1)
    with pytest.raises(ValueError):
        p.evaluate((0, 0), margin=0)
