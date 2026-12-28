"""ImgBB image storage."""

from importlib.metadata import version

from .ImgBBStorage import ImgBBStorage, ImageUpload

__version__ = version("swarmauri_storage_imgbb")
__all__ = ["ImgBBStorage", "ImageUpload"]
