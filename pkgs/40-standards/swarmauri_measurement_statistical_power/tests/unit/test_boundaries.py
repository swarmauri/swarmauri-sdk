import pytest
from swarmauri_measurement_statistical_power import StatisticalPowerMeasurement


@pytest.mark.unit
def test_boundaries():
    ev = StatisticalPowerMeasurement()
    assert ev.required_size({20: [True, True], 10: [False, True]}) == 20
    assert ev.required_size({20: [False, False]}) is None
    with pytest.raises(ValueError):
        ev.evaluate([1])
