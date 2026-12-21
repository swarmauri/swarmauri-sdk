from abc import ABC, abstractmethod
from typing import Any


class IOptimizer(ABC):
    @abstractmethod
    def optimize(self, candidates: Any, **constraints: Any) -> Any:
        pass
