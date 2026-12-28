import pytest
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from swarmauri_base.pseudometrics.PseudometricBase import PseudometricBase
from swarmauri_core.measurements import IPairwiseMeasurement
from swarmauri_core.divergences import IDivergence


class LegacyMetric(MetricBase):
    def distance(self, x, y):
        return abs(x - y)

    def distances(self, x, ys):
        return [self.distance(x, y) for y in ys]


class LegacySquared(SemimetricBase):
    def distance(self, x, y):
        return (x - y) ** 2


class Projection(PseudometricBase):
    def evaluate(self, x, y):
        return abs(x[0] - y[0])


@pytest.mark.unit
def test_legacy_scalar_and_batch_survive():
    metric = LegacyMetric()
    assert isinstance(metric, IPairwiseMeasurement)
    assert isinstance(metric, IDivergence)
    assert metric.distances(1, [1, 3]) == [0, 2]
    assert metric.evaluate_many(iter([1, 2]), iter([1, 3])) == [[0, 2], [1, 1]]
    assert metric.evaluate_many([1, 2], []) == [[], []]
    assert metric.evaluate_many([], [1]) == []
    assert LegacySquared().evaluate(0, 3) == 9


@pytest.mark.unit
def test_evaluate_only_provider_supports_old_callers():
    op = Projection()
    assert isinstance(op, IPairwiseMeasurement)
    assert not isinstance(op, IDivergence)
    assert op.distance([1], [2]) == 1
    assert op.distances([[1]], [[1, 2], [2]]) == [[0, 1]]
    assert op.check_weak_identity([1], [1, 2])
