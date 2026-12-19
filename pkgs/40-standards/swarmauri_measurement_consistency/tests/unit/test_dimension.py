import pytest
from swarmauri_measurement_consistency import ConsistencyMeasurement


@pytest.mark.unit
def test_events():
    m = ConsistencyMeasurement()
    assert m.classify([("v1", "v2"), ("v1", "v1")]) == [False, True]
    assert m.value == 0.5
    with pytest.raises(ValueError):
        m.evaluate([])
