"""Live-session event interface."""

from abc import ABC, abstractmethod
from typing import Any, Mapping


class ILiveEvent(ABC):
    kind: str
    payload: Any
    correlation: Mapping[str, str | None]

    @abstractmethod
    def get_payload(self) -> Any:
        pass
