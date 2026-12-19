import pytest
from swarmauri_core.measurements.types import ConfusionMatrix
from swarmauri_base.measurements.classification import (
    ConfusionMatrix as Legacy,
)
from swarmauri_base.measurements.contracts import (
    ConfusionMatrixMeasurementBase,
)


@pytest.mark.unit
def test_measure_envelope():
    class Sample(ConfusionMatrixMeasurementBase):
        def evaluate(self, matrix: ConfusionMatrix) -> float | None:
            return None

    assert Legacy is ConfusionMatrix
    result = Sample(unit="fraction").measure(Legacy(0, 0, 0))
    assert result.status == "undefined" and result.measurement == "Sample"
