from abc import ABC, abstractmethod
from typing import Any


class IEvolutionStrategy(ABC):
    @abstractmethod
    def evolve(
        self, parent: Any, baseline: Any, evaluate: Any, **options: Any
    ) -> Any:
        pass
