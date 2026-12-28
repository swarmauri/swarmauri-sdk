"""Evaluate aligned criteria without imputing unavailable observations."""

from swarmauri_base.ComponentBase import ComponentBase
from dataclasses import dataclass
from typing import ClassVar, Generic, TypeVar
from swarmauri_core.evaluator_results import (
    IEvaluationContext,
    IEvidence,
    IExpectation,
)
from .CompositeEvaluatorBase import CompositeEvaluatorBase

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


@ComponentBase.register_model()
class DimensionEvaluatorBase(CompositeEvaluatorBase):
    """Return raw fraction, normalized quality and evidence coverage."""

    dimension: ClassVar[str]
    measurement: ClassVar[type]
    action: ClassVar[str]

    def measure(self, observations):
        provider = self.measurement()
        events = provider.classify(observations)
        return provider.value, [e != provider.adverse for e in events]

    def evaluate(self, subject: Assessment, **kwargs):
        context = subject.context
        items = [c for c in subject.criteria if c.dimension == self.dimension]
        if not items:
            raise ValueError(f"No criteria for {self.dimension}")
        known = {
            c.expectation.id: c.values
            for c in items
            if c.applicable
            and c.values is not None
            and c.evidence.revision == context.subject.revision
            and c.evidence.level in {"observed", "verified"}
            and c.evidence.location.strip()
            and c.evidence.method.strip()
        }
        outcomes = {}
        measures = {}
        if known:
            rate, passes = self.measure(list(known.values()))
            outcomes = dict(zip(known, passes, strict=True))
            measures = {self.dimension: rate}
        children = []
        for c in items:
            name = c.expectation.id
            key = f"{self.dimension}:{name}"
            criterion = c.expectation.revised(id=key)
            outcome = (
                "not_applicable"
                if not c.applicable
                else "unknown"
                if name not in outcomes
                else "pass"
                if outcomes[name]
                else "fail"
            )
            finding = None
            if outcome in {"fail", "unknown"}:
                verify = outcome == "unknown"
                finding = self.records.Finding(
                    key,
                    self.dimension,
                    "verify"
                    if verify
                    else "blocker"
                    if criterion.mandatory
                    else "advisory",
                    "Collect current evidence" if verify else self.action,
                    f"Recheck {key} at the target revision",
                    name,
                )
            children.append(
                self.records.CheckResult(
                    criterion,
                    outcome,
                    criterion.expected,
                    self.records.EvaluationObservation(outcome, c.evidence),
                    finding,
                )
            )
        report = self.aggregate(context, children)
        return report.revised(
            measurements=measures,
            units={k: "fraction" for k in measures},
            score=sum(outcomes.values()) / len(outcomes) if known else None,
            scale="fraction passed among observed criteria",
        )
