from abc import ABC, abstractmethod
from typing import Any
from .IBrowserContext import IBrowserContext


class IBrowser(ABC):
    @abstractmethod
    async def new_context(self, **options: Any) -> IBrowserContext:
        pass

    @abstractmethod
    async def close(self) -> None:
        pass
