"""Record the outcome of a single criterion."""

from abc import ABC, abstractmethod
from typing import Self, Literal
from .IExpectation import IExpectation
from .IEvaluationObservation import IEvaluationObservation
from .IFinding import IFinding
from .structured import Outcome


class ICheckResult(ABC):
    """Record the outcome of a single criterion."""

    criterion: IExpectation
    outcome: Outcome
    reason: str
    observation: IEvaluationObservation
    finding: IFinding | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the versioned evaluation fields."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate an updated copy without modifying the original."""
