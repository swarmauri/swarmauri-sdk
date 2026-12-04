from importlib.metadata import PackageNotFoundError, version

from .SqliteGeoStore import SqliteGeoStore

try:
    __version__ = version("swarmauri_geostore_sqlite")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["SqliteGeoStore"]
