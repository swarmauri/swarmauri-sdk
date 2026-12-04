from importlib.metadata import PackageNotFoundError, version

from .PostgisGeoStore import PostgisGeoStore

try:
    __version__ = version("swarmauri_geostore_postgis")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["PostgisGeoStore"]
