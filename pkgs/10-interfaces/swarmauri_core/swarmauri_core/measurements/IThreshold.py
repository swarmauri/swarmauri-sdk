from abc import ABC, abstractmethod


class IThreshold(ABC):
    k: int

    @abstractmethod
    def get_k(self) -> int:
        pass
