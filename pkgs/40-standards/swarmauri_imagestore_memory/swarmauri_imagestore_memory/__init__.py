from importlib.metadata import PackageNotFoundError, version

from .MemoryImageStore import MemoryImageStore

try:
    __version__ = version("swarmauri_imagestore_memory")
except PackageNotFoundError:
    __version__ = "0.1.1"

__all__ = ["MemoryImageStore"]
