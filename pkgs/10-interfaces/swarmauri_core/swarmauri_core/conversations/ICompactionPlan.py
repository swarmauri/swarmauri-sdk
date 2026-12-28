"""A snapshot of the messages and rolling summary at planning time."""

from abc import ABC, abstractmethod
from typing import Self
from swarmauri_core.messages.IMessage import IMessage


class ICompactionPlan(ABC):
    """A snapshot of the messages and rolling summary at planning time."""

    messages: tuple[IMessage, ...]
    previous_summary: str | None
    start: int
    stop: int

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""

    @property
    @abstractmethod
    def older_messages(self) -> tuple[IMessage, ...]:
        pass
