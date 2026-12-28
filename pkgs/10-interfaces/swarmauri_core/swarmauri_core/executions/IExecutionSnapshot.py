"""Persist scheduling state, lifecycle intent and a driver identity."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IExecutionSnapshot(ABC):
    """Persist scheduling state, lifecycle intent and a driver identity."""

    execution_id: str
    task_id: str
    driver: str
    status: str
    state: dict[str, Any]
    result: Any
    error: str | None
    revision: int
    parent_id: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
