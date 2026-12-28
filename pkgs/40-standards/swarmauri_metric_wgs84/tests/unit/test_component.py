import pytest
from swarmauri_georecords_default import GeoPoint
from swarmauri_metric_wgs84 import WGS84GeodesicMetric


@pytest.mark.parametrize(
    ("start", "end", "expected"),
    [
        ((-41.32, 174.81), (40.96, -5.50), 19959679.26735382),
        ((0, 0), (0, 180), 20003931.458625447),
        ((0, 0), (0, 1), 111319.49079327357),
        ((0, 0), (90, 10), 10001965.729312724),
        ((0, 179), (0, -179), 222638.98158654713),
    ],
)
def test_reference_cases(start, end, expected):
    metric = WGS84GeodesicMetric()
    a, b = GeoPoint(*start), GeoPoint(*end)
    assert metric.distance(a, b) == pytest.approx(expected, rel=0, abs=0.0001)
    assert metric.distance(a, b) == metric.distance(b, a)
