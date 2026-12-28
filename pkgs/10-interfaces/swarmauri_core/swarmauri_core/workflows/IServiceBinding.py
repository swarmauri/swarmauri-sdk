"""Validate service details obtained through IServiceRegistry."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IServiceBinding(ABC):
    """Validate service details obtained through IServiceRegistry."""

    service: str
    subject: str
    audience: str
    endpoint: str
    protocol: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
