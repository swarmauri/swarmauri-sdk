"""Image payloads and metadata shared by image stores."""

from abc import ABC, abstractmethod
from .IStoredImage import IStoredImage as IStoredImage


class IImageStore(ABC):
    """Store image bytes and metadata as one logical record."""

    @abstractmethod
    async def put(self, image: IStoredImage) -> None:
        """Insert or replace an image by ID."""

    @abstractmethod
    async def get(self, image_id: str) -> IStoredImage | None:
        """Return the complete image or None if it is absent."""

    @abstractmethod
    async def delete(self, image_id: str) -> None:
        """Remove an image if present."""
