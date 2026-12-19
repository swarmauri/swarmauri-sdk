import pytest
from swarmauri_core.measurements import (
    IMeasurement,
    INullaryMeasurement,
    IUnaryMeasurement,
    IBinaryMeasurement,
    IPairwiseMeasurement,
)
from swarmauri_core.measurements.contracts import (
    IValueMeasurement,
    IConfusionMatrixMeasurement,
    IQuantityComparisonMeasurement,
)


@pytest.mark.unit
def test_nominal_ancestry():
    for child, parent in [
        (IValueMeasurement, INullaryMeasurement),
        (IConfusionMatrixMeasurement, IUnaryMeasurement),
        (IQuantityComparisonMeasurement, IBinaryMeasurement),
        (IPairwiseMeasurement, IBinaryMeasurement),
    ]:
        assert parent in child.__mro__
        assert IMeasurement in child.__mro__
