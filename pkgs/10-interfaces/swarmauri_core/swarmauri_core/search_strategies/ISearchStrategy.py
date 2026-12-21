from abc import ABC, abstractmethod
from typing import Any


class ISearchStrategy(ABC):
    @abstractmethod
    def propose(self, context: Any, **options: Any) -> Any:
        pass
