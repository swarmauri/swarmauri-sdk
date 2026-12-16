from abc import ABC, abstractmethod


class IClient(ABC):
    @abstractmethod
    def supports(self) -> frozenset[str]:
        pass
