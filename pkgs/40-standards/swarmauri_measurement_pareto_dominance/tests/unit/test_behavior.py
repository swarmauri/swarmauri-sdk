import pytest
from swarmauri_measurement_pareto_dominance import ParetoDominanceMeasurement


@pytest.mark.unit
def test_behavior():
    p = ParetoDominanceMeasurement()
    assert p.evaluate([1, 3], [1, 2], ["min", "max"]) is True
    assert p.calculate([1, 3], [1, 3], ["min", "max"]) is False
    with pytest.raises(ValueError):
        p.evaluate([1], [float("nan")], ["max"])
    assert p.value is False
