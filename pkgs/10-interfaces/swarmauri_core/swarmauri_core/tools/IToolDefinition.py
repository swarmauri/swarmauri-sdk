"""Describe an addressable tool and its input and output schemas."""

from abc import ABC, abstractmethod
from typing import Any, Self


class IToolDefinition(ABC):
    """Describe an addressable tool and its input and output schemas."""

    name: str
    reference: str
    description: str
    input_schema: dict[str, Any]
    output_schema: dict[str, Any] | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
