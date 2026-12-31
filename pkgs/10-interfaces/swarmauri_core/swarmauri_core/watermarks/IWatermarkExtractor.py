from abc import ABC, abstractmethod
from typing import Generic, TypeVar

ImageT = TypeVar("ImageT")


class IWatermarkExtractor(ABC, Generic[ImageT]):
    @abstractmethod
    def extract(self, image: ImageT) -> bytes | None:
        """Recover the payload blindly or return None if unrecognized."""
        pass
