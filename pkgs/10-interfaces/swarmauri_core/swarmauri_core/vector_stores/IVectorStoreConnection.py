"""Connection lifecycle shared by persistent and cloud vector stores."""

from abc import ABC, abstractmethod


class IVectorStoreConnection(ABC):
    @abstractmethod
    def connect(self) -> None: ...

    @abstractmethod
    def disconnect(self) -> None: ...
