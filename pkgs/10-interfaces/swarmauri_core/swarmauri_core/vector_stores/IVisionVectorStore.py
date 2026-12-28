from abc import ABC, abstractmethod
from swarmauri_core.image_stores import IStoredImage
from swarmauri_core.measurements.types import RealVector


class IVisionVectorStore(ABC):
    @abstractmethod
    def find(
        self, vector: RealVector, top_k: int = 5
    ) -> tuple[IStoredImage, ...]:
        """Return up to top_k images nearest to vector, closest first."""
        pass
