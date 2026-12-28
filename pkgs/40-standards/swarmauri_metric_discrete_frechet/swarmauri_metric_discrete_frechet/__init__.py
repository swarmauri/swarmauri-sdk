from importlib.metadata import PackageNotFoundError, version

from .DiscreteFrechetMetric import DiscreteFrechetMetric

try:
    __version__ = version("swarmauri_metric_discrete_frechet")
except PackageNotFoundError:
    __version__ = "0.1.1"

__all__ = ["DiscreteFrechetMetric"]
