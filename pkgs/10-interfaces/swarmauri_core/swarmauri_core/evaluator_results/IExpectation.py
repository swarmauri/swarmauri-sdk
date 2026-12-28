"""Describe a criterion and its source of authority."""

from abc import ABC, abstractmethod
from typing import Self, Literal


class IExpectation(ABC):
    """Describe a criterion and its source of authority."""

    id: str
    expected: str
    source: str
    required: bool
    authority: Literal["explicit", "policy", "suggestion"]
    version: str
    rationale: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the versioned evaluation fields."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate an updated copy without modifying the original."""

    @property
    @abstractmethod
    def mandatory(self) -> bool:
        """Whether this criterion participates in the required gate."""
