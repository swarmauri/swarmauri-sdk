from swarmauri_georecords_default import GeoPoint
from swarmauri_metric_haversine import HaversineMetric

metric = HaversineMetric()
print(round(metric.distance(GeoPoint(0, 0), GeoPoint(0, 1))))
