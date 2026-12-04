"""Image payloads and metadata shared by image stores."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class StoredImage:
    """Image bytes with caller-supplied metadata."""

    id: str
    data: bytes
    media_type: str
    width: int | None = None
    height: int | None = None
    provenance: str | None = None

    def __post_init__(self) -> None:
        if not self.id or not self.data:
            raise ValueError("image id and data must not be empty")
        if not isinstance(self.data, bytes):
            raise TypeError("image data must be immutable bytes")
        if (
            not self.media_type.startswith("image/")
            or len(self.media_type) == 6
        ):
            raise ValueError("media_type must identify an image")
        if any(
            value is not None and value <= 0
            for value in (self.width, self.height)
        ):
            raise ValueError("image dimensions must be positive")

    @property
    def sha256(self) -> str:
        return sha256(self.data).hexdigest()


class IImageStore(ABC):
    """Store image bytes and metadata as one logical record."""

    @abstractmethod
    async def put(self, image: StoredImage) -> None:
        """Insert or replace an image by ID."""

    @abstractmethod
    async def get(self, image_id: str) -> StoredImage | None:
        """Return the complete image or None if it is absent."""

    @abstractmethod
    async def delete(self, image_id: str) -> None:
        """Remove an image if present."""
