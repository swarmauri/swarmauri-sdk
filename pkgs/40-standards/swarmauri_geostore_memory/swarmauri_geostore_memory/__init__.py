from importlib.metadata import PackageNotFoundError, version

from .MemoryGeoStore import MemoryGeoStore

try:
    __version__ = version("swarmauri_geostore_memory")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["MemoryGeoStore"]
