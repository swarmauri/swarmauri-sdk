import math

import pytest
from swarmauri_metric_angular import AngularMetric


def test_unit_vectors():
    metric = AngularMetric()
    assert metric.distance([1.0, 0.0], [0.0, 1.0]) == pytest.approx(
        math.pi / 2
    )
    assert metric.distance([1.0, 0.0], [-1.0, 0.0]) == pytest.approx(math.pi)
    assert metric.distance([1.0, 0.0], [1.0, 1e-12]) > 0
    with pytest.raises(ValueError, match="unit"):
        metric.distance([2.0, 0.0], [1.0, 0.0])
