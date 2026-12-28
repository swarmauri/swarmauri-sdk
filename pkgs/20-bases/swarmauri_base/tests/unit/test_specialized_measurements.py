import pytest
from swarmauri_base.measurements.contracts import (
    VectorPairwiseMeasurementBase,
    DistributionPairwiseMeasurementBase,
)
from swarmauri_core.measurements import IPairwiseMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "base",
    [VectorPairwiseMeasurementBase, DistributionPairwiseMeasurementBase],
)
def test_cartesian_iterators(base):
    class Difference(base):
        def evaluate(self, left, right):
            return left[0] - right[0]

    obj = Difference(unit="difference")
    assert IPairwiseMeasurement in type(obj).__mro__
    assert obj.evaluate_many(iter([(1,), (2,)]), iter([(0,), (3,)])) == [
        [1, -2],
        [2, -1],
    ]
    assert obj.measure((1,), (1,)).value == 0
