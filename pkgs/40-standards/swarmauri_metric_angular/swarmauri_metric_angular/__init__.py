from importlib.metadata import PackageNotFoundError, version

from .AngularMetric import AngularMetric

try:
    __version__ = version("swarmauri_metric_angular")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["AngularMetric"]
