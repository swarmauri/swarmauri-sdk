import pytest
from swarmauri_measurement_coverage import CoverageMeasurement


@pytest.mark.unit
def test_events():
    m = CoverageMeasurement()
    assert m.classify([(False,), (True,)]) == [False, True]
    assert m.value == 0.5
    with pytest.raises(ValueError):
        m.evaluate([])
