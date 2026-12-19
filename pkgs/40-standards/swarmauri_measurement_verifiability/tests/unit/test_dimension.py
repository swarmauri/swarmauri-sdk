import pytest
from swarmauri_measurement_verifiability import VerifiabilityMeasurement


@pytest.mark.unit
def test_events():
    m = VerifiabilityMeasurement()
    assert m.classify([(True, False), (True, True)]) == [False, True]
    assert m.value == 0.5
    with pytest.raises(ValueError):
        m.evaluate([])
