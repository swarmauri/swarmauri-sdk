from abc import ABC, abstractmethod
from typing import Any
from collections.abc import AsyncIterator


class IClientEvents(ABC):
    @abstractmethod
    def events(self) -> AsyncIterator[dict[str, Any]]:
        pass
