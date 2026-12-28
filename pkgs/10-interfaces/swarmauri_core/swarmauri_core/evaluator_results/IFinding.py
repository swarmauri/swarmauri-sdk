"""Describe an action and the check that resolves it."""

from abc import ABC, abstractmethod
from typing import Self, Literal


class IFinding(ABC):
    """Describe an action and the check that resolves it."""

    key: str
    category: str
    severity: Literal["blocker", "verify", "advisory"]
    action: str
    recheck: str
    item: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the versioned evaluation fields."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate an updated copy without modifying the original."""
