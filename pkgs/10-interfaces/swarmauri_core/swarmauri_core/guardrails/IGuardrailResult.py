"""A policy decision with optional diagnostic information."""

from abc import ABC, abstractmethod
from collections.abc import Mapping
from typing import Any, Self


class IGuardrailResult(ABC):
    """A policy decision with optional diagnostic information."""

    allowed: bool
    reason: str | None
    metadata: Mapping[str, Any]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Revalidate a copy with the supplied field changes."""

    @abstractmethod
    def __bool__(self) -> bool:
        """Return the admission decision."""
