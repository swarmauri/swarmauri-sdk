from abc import ABC, abstractmethod
from typing import Generic, TypeVar

ImageT = TypeVar("ImageT")


class IWatermarkEmbedder(ABC, Generic[ImageT]):
    @abstractmethod
    def embed(self, image: ImageT, payload: bytes) -> ImageT:
        """Return a marked copy without mutating the input."""
        pass
