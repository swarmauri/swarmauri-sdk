"""Bind one evaluation to its policy, scope and run."""

from abc import ABC, abstractmethod
from typing import Self, Literal
from .ISubjectRef import ISubjectRef


class IEvaluationContext(ABC):
    """Bind one evaluation to its policy, scope and run."""

    subject: ISubjectRef
    scope: str
    policy: str
    run_id: str
    versions: dict[str, str]
    baseline_id: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the versioned evaluation fields."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate an updated copy without modifying the original."""
