from math import pi

import pytest
from swarmauri_georecords_default import GeoPoint
from swarmauri_metric_haversine import HaversineMetric


def test_equator_and_poles():
    metric = HaversineMetric(radius_m=1)
    assert metric.distance(GeoPoint(0, 0), GeoPoint(0, 90)) == pytest.approx(
        pi / 2
    )
    assert metric.distance(GeoPoint(0, 0), GeoPoint(0, 180)) == pytest.approx(
        pi
    )
    assert metric.distance(GeoPoint(90, 40), GeoPoint(90, -140)) == 0


def test_antimeridian_and_near_antipodes():
    metric = HaversineMetric(radius_m=1)
    a, b = GeoPoint(0, 179.9), GeoPoint(0, -179.9)
    assert metric.distance(a, b) == pytest.approx(pi / 900)
    assert metric.check_symmetry(a, b)
    assert metric.distance(GeoPoint(0, 0), GeoPoint(0, 179.999999)) < pi


def test_batch_and_invalid_input():
    metric = HaversineMetric()
    point = GeoPoint(0, 0)
    assert metric.distances([point], [point]) == [[0]]
    with pytest.raises(ValueError):
        GeoPoint(float("nan"), 0)
    with pytest.raises(ValueError):
        HaversineMetric(radius_m=float("inf"))
