import pytest
from swarmauri_metric_normalizedhamming import NormalizedHammingMetric
from swarmauri_core.metrics.IBinaryVectorMetric import IBinaryVectorMetric


@pytest.mark.unit
def test_domain_contract():
    op = NormalizedHammingMetric()
    assert isinstance(op, IBinaryVectorMetric)
    assert op.evaluate((True, False), (True, True)) == pytest.approx(0.5)
    assert op.evaluate((True, True), (True, False)) == pytest.approx(0.5)
