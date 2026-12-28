"""The settled value for one call, including a possible denial."""

from abc import ABC, abstractmethod
from typing import Any, Self
from .IProposedToolCall import IProposedToolCall


class IToolStepResult(ABC):
    """The settled value for one call, including a possible denial."""

    call: IProposedToolCall
    value: Any

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
