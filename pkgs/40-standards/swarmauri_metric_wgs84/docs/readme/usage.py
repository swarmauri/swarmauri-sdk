from swarmauri_georecords_default import GeoPoint
from swarmauri_metric_wgs84 import WGS84GeodesicMetric

print(round(WGS84GeodesicMetric().distance(GeoPoint(0, 0), GeoPoint(0, 1))))
