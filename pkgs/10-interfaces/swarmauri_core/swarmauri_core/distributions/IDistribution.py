from abc import ABC, abstractmethod
from typing import Any


class IDistribution(ABC):
    @abstractmethod
    def probability(self, value: Any) -> float:
        pass

    @abstractmethod
    def support(self) -> tuple[Any, ...]:
        pass
