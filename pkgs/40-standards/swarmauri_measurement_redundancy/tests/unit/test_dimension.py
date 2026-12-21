import pytest
from swarmauri_measurement_redundancy import RedundancyMeasurement


@pytest.mark.unit
def test_events():
    m = RedundancyMeasurement()
    assert m.classify([(True, False), (True, True)]) == [True, False]
    assert m.value == 0.5
    with pytest.raises(ValueError):
        m.evaluate([])
