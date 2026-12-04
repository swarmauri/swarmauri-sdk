from importlib.metadata import PackageNotFoundError, version

from .HaversineMetric import HaversineMetric

try:
    __version__ = version("swarmauri_metric_haversine")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["HaversineMetric"]
