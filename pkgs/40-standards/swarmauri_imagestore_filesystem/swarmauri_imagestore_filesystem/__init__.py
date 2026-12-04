from importlib.metadata import PackageNotFoundError, version

from .FilesystemImageStore import FilesystemImageStore

try:
    __version__ = version("swarmauri_imagestore_filesystem")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["FilesystemImageStore"]
