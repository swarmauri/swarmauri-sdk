import pytest
from swarmauri_measurement_directional_alignment import (
    DirectionalAlignmentMeasurement,
)


@pytest.mark.unit
def test_behavior():
    p = DirectionalAlignmentMeasurement()
    assert p.evaluate([1, 1], [2, 1], [0, 1]) == -1
    assert p.calculate([1], [1], [2]) is None
    with pytest.raises(ValueError):
        p.evaluate([1], [2, 3], [4])
    assert p.value is None
