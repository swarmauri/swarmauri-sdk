"""Preserve nested results and their coverage, measurements and verdict."""

from abc import ABC, abstractmethod
from typing import Self, Literal
from .IEvaluationContext import IEvaluationContext
from .ICheckResult import ICheckResult
from .structured import Verdict


class IEvaluationResult(ABC):
    """Preserve nested results and their coverage, measurements and verdict."""

    context: IEvaluationContext
    verdict: Verdict
    children: tuple[ICheckResult | Self, ...]
    counts: dict[str, int]
    coverage: float | None
    measurements: dict[str, float]
    units: dict[str, str]
    score: float | None
    scale: str | None
    schema_version: Literal[1]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the versioned evaluation fields."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate an updated copy without modifying the original."""
