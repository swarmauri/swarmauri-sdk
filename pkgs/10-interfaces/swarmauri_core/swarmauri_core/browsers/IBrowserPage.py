from abc import ABC, abstractmethod
from typing import Any


class IBrowserPage(ABC):
    @abstractmethod
    async def navigate(self, url: str) -> None:
        pass

    @abstractmethod
    async def perform(self, action: str, **arguments: Any) -> Any:
        pass
