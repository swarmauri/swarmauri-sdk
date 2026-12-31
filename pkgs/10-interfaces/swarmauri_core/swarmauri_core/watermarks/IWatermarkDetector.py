from abc import ABC, abstractmethod
from typing import Generic, TypeVar

ImageT = TypeVar("ImageT")


class IWatermarkDetector(ABC, Generic[ImageT]):
    @abstractmethod
    def detect(self, image: ImageT) -> bool:
        """Report whether a recognizable watermark is present."""
        pass
