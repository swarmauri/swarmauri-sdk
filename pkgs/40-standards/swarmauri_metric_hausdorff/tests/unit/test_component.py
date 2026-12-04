from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_metric_hausdorff import HausdorffMetric


class AbsoluteMetric(MetricBase):
    def distance(self, x, y):
        return abs(x - y)


def test_finite_sets():
    metric = HausdorffMetric(ground=AbsoluteMetric())
    assert metric.distance([0, 2, 0], [2, 0]) == 0
    assert metric.distance([0, 2], [0, 1, 3]) == 1
    assert metric.check_identity_of_indiscernibles([0, 2, 0], [2, 0])
