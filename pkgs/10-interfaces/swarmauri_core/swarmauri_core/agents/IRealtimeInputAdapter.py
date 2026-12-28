from abc import ABC, abstractmethod
from typing import Any
from swarmauri_core.live_models.ILiveInput import ILiveInput


class IRealtimeInputAdapter(ABC):
    @abstractmethod
    def adapt(self, value: Any) -> ILiveInput:
        """Convert one caller input to a live session input."""
        pass
