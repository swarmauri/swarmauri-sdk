from abc import ABC, abstractmethod
from typing import Any
from swarmauri_core.live_models.ILiveEvent import ILiveEvent


class IRealtimeOutputAdapter(ABC):
    @abstractmethod
    def handle(self, event: ILiveEvent) -> Any:
        """Consume a live event synchronously."""
        pass

    @abstractmethod
    async def ahandle(self, event: ILiveEvent) -> Any:
        """Consume a live event asynchronously."""
        pass
