"""Live-session input interface."""

from abc import ABC, abstractmethod
from typing import Any


class ILiveInput(ABC):
    kind: str
    payload: Any
    mime_type: str | None
    correlation_id: str | None

    @abstractmethod
    def get_payload(self) -> Any:
        pass
