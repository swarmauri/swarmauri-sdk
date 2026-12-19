import pytest
from swarmauri_measurement_correctness import CorrectnessMeasurement


@pytest.mark.unit
def test_events():
    m = CorrectnessMeasurement()
    assert m.classify([(41, 42), (42, 42)]) == [False, True]
    assert m.value == 0.5
    with pytest.raises(ValueError):
        m.evaluate([])
