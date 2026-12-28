"""Pair an observed value with its evidence."""

from abc import ABC, abstractmethod
from typing import Self, Literal
from .IEvidence import IEvidence


class IEvaluationObservation(ABC):
    """Pair an observed value with its evidence."""

    value: str
    evidence: IEvidence

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the versioned evaluation fields."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate an updated copy without modifying the original."""
