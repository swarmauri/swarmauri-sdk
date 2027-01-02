import pytest
from swarmauri_measurement_information_density import (
    InformationDensityMeasurement,
)


@pytest.mark.unit
def test_value_and_rejected_update():
    provider = InformationDensityMeasurement()
    assert provider.evaluate(3, 10) == pytest.approx(0.3)
    with pytest.raises(ValueError):
        provider.calculate(True, 10)
    assert provider.value == pytest.approx(0.3)
