from importlib.metadata import PackageNotFoundError, version

from .HausdorffMetric import HausdorffMetric

try:
    __version__ = version("swarmauri_metric_hausdorff")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["HausdorffMetric"]
