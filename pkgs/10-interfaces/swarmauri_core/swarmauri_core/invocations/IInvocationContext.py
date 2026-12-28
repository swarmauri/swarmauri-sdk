"""Carry host-established identity and task authority."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IInvocationContext(ABC):
    """Carry host-established identity and task authority."""

    actor: str
    task_id: str
    grant_id: str | None
    execution_id: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
