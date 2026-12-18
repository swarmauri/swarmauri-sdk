import pytest
from swarmauri_measurement_drift import DriftMeasurement


@pytest.mark.unit
def test_events():
    m = DriftMeasurement()
    assert m.classify([("v2", "v1"), ("v1", "v1")]) == [True, False]
    assert m.value == 0.5
    with pytest.raises(ValueError):
        m.evaluate([])
