import pytest
from swarmauri_quasimetric_asymmetric_edit import AsymmetricEditQuasimetric


@pytest.mark.unit
def test_measurement():
    measurement = AsymmetricEditQuasimetric(insertion_cost=5, deletion_cost=1)
    x, y = "a", "abc"
    assert measurement.distance(x, x) == pytest.approx(0)
    assert measurement.distance(x, y) == pytest.approx(10)
    assert measurement.distances([x], [x, y])[0] == pytest.approx([0, 10])
    assert measurement.distance(y, x) == pytest.approx(2)
    with pytest.raises(ValueError):
        AsymmetricEditQuasimetric(insertion_cost=0, deletion_cost=1)
