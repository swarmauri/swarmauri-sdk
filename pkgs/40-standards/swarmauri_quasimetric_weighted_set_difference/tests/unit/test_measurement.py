import pytest
from swarmauri_quasimetric_weighted_set_difference import (
    WeightedSetDifferenceQuasimetric,
)


@pytest.mark.unit
def test_measurement():
    measurement = WeightedSetDifferenceQuasimetric(
        addition_cost=5, removal_cost=1
    )
    x, y = {"read"}, {"read", "write", "search"}
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(10)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx([0, 10])
    assert measurement.evaluate(y, x) == pytest.approx(2)
    with pytest.raises(ValueError):
        WeightedSetDifferenceQuasimetric(addition_cost=0, removal_cost=1)
