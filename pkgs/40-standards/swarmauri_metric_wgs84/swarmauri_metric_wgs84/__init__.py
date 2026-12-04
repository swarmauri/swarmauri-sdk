from importlib.metadata import PackageNotFoundError, version

from .WGS84GeodesicMetric import WGS84GeodesicMetric

try:
    __version__ = version("swarmauri_metric_wgs84")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["WGS84GeodesicMetric"]
