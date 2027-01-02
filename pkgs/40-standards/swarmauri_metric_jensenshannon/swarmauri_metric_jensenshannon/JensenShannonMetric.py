from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from math import sqrt
from swarmauri_divergence_jensen_shannon import JensenShannonDivergence


@ComponentBase.register_type(MetricBase, "JensenShannonMetric")
class JensenShannonMetric(MetricBase):
    """Compare aligned probabilities with Jensen-Shannon distance
    in square root nats."""

    type: Literal["JensenShannonMetric"] = "JensenShannonMetric"

    unit: Literal["bits", "nats"] = "nats"

    def evaluate(self, x, y):
        d = JensenShannonDivergence(unit=self.unit).evaluate(x, y)
        return sqrt(d)
