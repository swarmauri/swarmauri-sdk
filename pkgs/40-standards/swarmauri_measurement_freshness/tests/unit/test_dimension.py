import pytest
from swarmauri_measurement_freshness import FreshnessMeasurement


@pytest.mark.unit
def test_events():
    m = FreshnessMeasurement()
    assert m.classify([(61, 60), (60, 60)]) == [False, True]
    assert m.value == 0.5
    with pytest.raises(ValueError):
        m.evaluate([])
