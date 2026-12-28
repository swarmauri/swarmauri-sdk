from abc import ABC, abstractmethod
from typing import Any


class IBrowserFrame(ABC):
    @abstractmethod
    async def evaluate_handle(self, expression: str) -> Any:
        pass
