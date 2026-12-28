from abc import ABC, abstractmethod
from swarmauri_core.image_stores import IStoredImage
from swarmauri_core.measurements.types import RealVector


class IVisionEmbedding(ABC):
    @abstractmethod
    def represent(self, image: IStoredImage) -> RealVector:
        """Return a fixed-dimensional representation of one image."""
        pass
