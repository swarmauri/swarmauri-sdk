import pytest
from swarmauri_measurement_conformance import ConformanceMeasurement


@pytest.mark.unit
def test_events():
    m = ConformanceMeasurement()
    assert m.classify([(False,), (True,)]) == [False, True]
    assert m.value == 0.5
    with pytest.raises(ValueError):
        m.evaluate([])
