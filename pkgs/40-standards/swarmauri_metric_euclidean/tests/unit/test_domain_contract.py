import pytest
from swarmauri_metric_euclidean import EuclideanMetric
from swarmauri_core.metrics.IRealVectorMetric import IRealVectorMetric


@pytest.mark.unit
def test_domain_contract():
    op = EuclideanMetric()
    assert isinstance(op, IRealVectorMetric)
    assert op.evaluate((0.0, 0.0), (3.0, 4.0)) == pytest.approx(5.0)
    assert op.evaluate((3.0, 4.0), (0.0, 0.0)) == pytest.approx(5.0)
