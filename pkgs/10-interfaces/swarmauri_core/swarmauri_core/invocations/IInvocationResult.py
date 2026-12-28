"""Return a result correlated with the submitted invocation."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IInvocationResult(ABC):
    """Return a result correlated with the submitted invocation."""

    invocation_id: str
    value: Any

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
