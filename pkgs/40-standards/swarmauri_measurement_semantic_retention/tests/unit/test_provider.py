import pytest
from swarmauri_measurement_semantic_retention import (
    SemanticRetentionMeasurement,
)


@pytest.mark.unit
def test_value_and_rejected_update():
    provider = SemanticRetentionMeasurement()
    assert provider.evaluate([1, 0], [3, 1]) == pytest.approx(0.75)
    with pytest.raises(ValueError):
        provider.calculate([1], [0])
    assert provider.value == pytest.approx(0.75)
