from abc import ABC, abstractmethod
from typing import Generic, TypeVar

ImageT = TypeVar("ImageT")


class IWatermarkExtractor(ABC, Generic[ImageT]):
    @abstractmethod
    def extract(self, image: ImageT) -> bytes | None:
        """Recover a payload blindly, or return None for an unrecognized mark."""
        pass
