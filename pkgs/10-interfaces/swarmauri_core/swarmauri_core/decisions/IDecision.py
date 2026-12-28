"""Propose a task transition or a transition for one named binding."""

from abc import ABC, abstractmethod
from typing import Self, Any
from swarmauri_core.decisions.models import Action


class IDecision(ABC):
    """Propose a task transition or a transition for one named binding."""

    action: Action
    target: str
    question: str
    driver: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
