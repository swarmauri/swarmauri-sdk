import pytest
from swarmauri_measurement_compression_ratio import CompressionRatioMeasurement


@pytest.mark.unit
def test_value_and_rejected_update():
    provider = CompressionRatioMeasurement()
    assert provider.evaluate(6, 3) == pytest.approx(2)
    with pytest.raises(ValueError):
        provider.calculate(1, 0)
    assert provider.value == pytest.approx(2)
