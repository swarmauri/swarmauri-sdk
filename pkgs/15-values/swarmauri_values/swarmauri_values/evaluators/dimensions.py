"""Evaluate aligned criteria without imputing unavailable observations."""

from dataclasses import dataclass
from typing import Generic, TypeVar
from swarmauri_core.evaluator_results import (
    IEvaluationContext,
    IEvidence,
    IExpectation,
)


ExpectationT = TypeVar("ExpectationT", bound=IExpectation)
EvidenceT = TypeVar("EvidenceT", bound=IEvidence)
ContextT = TypeVar("ContextT", bound=IEvaluationContext)


@dataclass(frozen=True)
class Criterion(Generic[ExpectationT, EvidenceT]):
    """One capability on one dimension. None means unknown."""

    dimension: str
    expectation: ExpectationT
    evidence: EvidenceT
    values: tuple | None = None
    applicable: bool = True

    def __post_init__(self):
        if not self.dimension.strip() or not self.expectation.id.strip():
            raise ValueError("Expected dimension and capability ID")
        if type(self.applicable) is not bool:
            raise ValueError("Applicability must be explicit")
        if self.values is not None and not isinstance(self.values, tuple):
            raise TypeError("Expected a tuple of observations")


CriterionT = TypeVar("CriterionT", bound=Criterion)


@dataclass(frozen=True)
class Assessment(Generic[ContextT, CriterionT]):
    context: ContextT
    criteria: tuple[CriterionT, ...]

    def __post_init__(self):
        keys = {(r.dimension, r.expectation.id) for r in self.criteria}
        if not keys or len(keys) != len(self.criteria):
            raise ValueError("Expected unique nonempty criteria")
        subject = self.context.subject
        if not all(
            v.strip()
            for v in (
                subject.id,
                subject.revision,
                self.context.policy,
                self.context.scope,
            )
        ):
            raise ValueError("Incomplete evaluation context")

    def to_payload(self):
        """Export a snapshot without component or logger configuration."""
        return {
            "context": self.context.to_payload(),
            "criteria": tuple(
                {
                    "dimension": c.dimension,
                    "expectation": c.expectation.to_payload(),
                    "evidence": c.evidence.to_payload(),
                    "values": c.values,
                    "applicable": c.applicable,
                }
                for c in self.criteria
            ),
        }
