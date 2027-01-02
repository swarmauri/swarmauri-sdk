import pytest
from swarmauri_measurement_filler_ratio import FillerRatioMeasurement


@pytest.mark.unit
def test_value_and_rejected_update():
    provider = FillerRatioMeasurement()
    assert provider.evaluate(0, 3) == pytest.approx(0)
    with pytest.raises(ValueError):
        provider.calculate(4, 3)
    assert provider.value == pytest.approx(0)
