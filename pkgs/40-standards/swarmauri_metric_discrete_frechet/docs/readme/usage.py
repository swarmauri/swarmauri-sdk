from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.metrics.MetricChecksMixin import MetricChecksMixin
from swarmauri_metric_discrete_frechet import DiscreteFrechetMetric


class AbsoluteMetric(MetricChecksMixin, MetricBase):
    def distance(self, x, y):
        return abs(x - y)


print(
    DiscreteFrechetMetric(ground=AbsoluteMetric()).distance([0, 0, 1], [0, 1])
)
