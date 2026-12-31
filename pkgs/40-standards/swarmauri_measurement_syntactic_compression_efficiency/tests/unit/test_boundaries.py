import pytest
from swarmauri_measurement_syntactic_compression_efficiency import (
    SyntacticCompressionEfficiencyMeasurement,
)


@pytest.mark.unit
def test_boundaries():
    ev = SyntacticCompressionEfficiencyMeasurement()
    assert ev.evaluate(0, 0, equivalent=True) == 1
    assert ev.evaluate(3, 0, equivalent=False) == 0
    with pytest.raises(ValueError):
        ev.evaluate(-1, 0, equivalent=True)
