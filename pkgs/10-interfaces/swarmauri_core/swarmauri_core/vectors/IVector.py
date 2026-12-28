from abc import ABC, abstractmethod


class IVector(ABC):
    """
    Interface for a high-dimensional data vector. This interface defines the
    basic structure and operations for interacting with vectors in various
    applications,
    such as machine learning, information retrieval, and similarity search.
    """

    @abstractmethod
    def __len__(self) -> int:
        """Return the number of coordinates."""
        pass
