from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_metric_discrete_frechet import DiscreteFrechetMetric


class AbsoluteMetric(MetricBase):
    def distance(self, x, y):
        return abs(x - y)


def test_order_and_stuttering():
    metric = DiscreteFrechetMetric(ground=AbsoluteMetric())
    assert metric.distance([0, 0, 2], [0, 2]) == 0
    assert metric.distance([0, 2], [2, 0]) == 2
    assert metric.distance([0, 10, 20], [0, 2, 10, 20]) == 2
    assert metric.check_identity_of_indiscernibles([0, 0, 2], [0, 2])
