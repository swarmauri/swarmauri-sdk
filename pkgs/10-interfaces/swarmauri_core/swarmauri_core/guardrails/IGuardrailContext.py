"""An operation and optional inputs, outputs and policy-specific data."""

from abc import ABC, abstractmethod
from collections.abc import Mapping
from typing import Any, Self


class IGuardrailContext(ABC):
    """An operation and optional inputs, outputs and policy-specific data."""

    operation: str
    input: Any
    output: Any
    metadata: Mapping[str, Any]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Revalidate a copy with the supplied field changes."""
