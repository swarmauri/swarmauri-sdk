from abc import ABC, abstractmethod


class IMaxSize(ABC):
    max_size: int

    @abstractmethod
    def get_max_size(self) -> int:
        pass
