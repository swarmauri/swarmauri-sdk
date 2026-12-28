import warnings
from .WassersteinMetric import WassersteinMetric


__all__ = ["WassersteinMetric"]

try:
    # For Python 3.8 and newer
    from importlib.metadata import version, PackageNotFoundError
except ImportError:
    # For older Python versions, use the backport
    from importlib_metadata import version, PackageNotFoundError

try:
    __version__ = version("swamauri_metric_wasserstein")
except PackageNotFoundError:
    # If the package is not installed (for example, during development)
    __version__ = "0.0.0"

warnings.warn(
    "swamauri_metric_wasserstein is deprecated. "
    "Use swarmauri_pseudometric_wasserstein for samples or "
    "swarmauri_metric_wasserstein for measures.",
    DeprecationWarning,
    stacklevel=2,
)
