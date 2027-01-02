import pytest
from swarmauri_measurement_compression_efficiency import (
    CompressionEfficiencyMeasurement,
)


@pytest.mark.unit
def test_value_and_rejected_update():
    provider = CompressionEfficiencyMeasurement()
    assert provider.evaluate(0.75, 0.5) == pytest.approx(1.5)
    with pytest.raises(ValueError):
        provider.calculate(1.1, 1)
    assert provider.value == pytest.approx(1.5)
