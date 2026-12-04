from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.metrics.MetricChecksMixin import MetricChecksMixin
from swarmauri_metric_hausdorff import HausdorffMetric


class AbsoluteMetric(MetricChecksMixin, MetricBase):
    def distance(self, x, y):
        return abs(x - y)


print(HausdorffMetric(ground=AbsoluteMetric()).distance([0, 1], [2, 3]))
