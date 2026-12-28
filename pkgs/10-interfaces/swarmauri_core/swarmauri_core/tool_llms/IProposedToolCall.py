"""A call correlated by the runner ID and, when available, provider ID."""

from abc import ABC, abstractmethod
from typing import Any, Self


class IProposedToolCall(ABC):
    """A call correlated by the runner ID and, when available, provider ID."""

    call_id: str
    name: str
    arguments: dict[str, Any] | str
    provider_call_id: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
