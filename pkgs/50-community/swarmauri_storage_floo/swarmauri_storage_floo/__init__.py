try:
    from importlib.metadata import PackageNotFoundError, version
except ImportError:  # pragma: no cover
    from importlib_metadata import PackageNotFoundError, version

from .floo_storage_adapter import FlooStorageAdapter

__all__ = ["FlooStorageAdapter", "PackageNotFoundError", "version"]
