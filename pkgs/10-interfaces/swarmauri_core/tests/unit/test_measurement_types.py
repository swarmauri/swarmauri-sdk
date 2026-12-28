import pytest
from swarmauri_measurementrecords_default import (
    ConfusionMatrix,
    MeasurementResult,
)


@pytest.mark.unit
def test_counts_and_undefined():
    assert (
        MeasurementResult(None, "fraction", "precision").status == "undefined"
    )
    assert MeasurementResult(0, "fraction", "precision").status == "defined"
    with pytest.raises(ValueError):
        ConfusionMatrix(True, 0, 0)
