"""Portable evaluation records. Evidence stores references, not source text."""

from dataclasses import dataclass, field
from typing import Literal

Outcome = Literal[
    "pass",
    "fail",
    "partial",
    "unknown",
    "blocked",
    "skipped",
    "not_applicable",
    "error",
]
Verdict = Literal["ready", "blocked", "indeterminate", "not_applicable"]


@dataclass(frozen=True)
class SubjectRef:
    kind: str
    id: str
    revision: str


@dataclass(frozen=True)
class EvaluationContext:
    subject: SubjectRef
    scope: str
    policy: str
    run_id: str
    versions: dict[str, str] = field(default_factory=dict)
    baseline_id: str | None = None


@dataclass(frozen=True)
class Expectation:
    id: str
    expected: str
    source: str
    required: bool = True
    authority: Literal["explicit", "policy", "suggestion"] = "policy"
    version: str = "1"
    rationale: str = ""

    @property
    def mandatory(self) -> bool:
        return self.required and self.authority != "suggestion"


@dataclass(frozen=True)
class Evidence:
    location: str
    revision: str
    method: str
    level: Literal["observed", "claimed", "unavailable", "verified"]
    digest: str = ""
    timestamp: str = ""


@dataclass(frozen=True)
class Observation:
    value: str
    evidence: Evidence


@dataclass(frozen=True)
class Finding:
    key: str
    category: str
    severity: Literal["blocker", "verify", "advisory"]
    action: str
    recheck: str
    item: str = ""


@dataclass(frozen=True)
class CheckResult:
    criterion: Expectation
    outcome: Outcome
    reason: str
    observation: Observation
    finding: Finding | None = None


@dataclass(frozen=True)
class EvaluationResult:
    context: EvaluationContext
    verdict: Verdict
    children: tuple["CheckResult | EvaluationResult", ...]
    counts: dict[str, int]
    coverage: float | None
    measurements: dict[str, float] = field(default_factory=dict)
    units: dict[str, str] = field(default_factory=dict)
    score: float | None = None
    scale: str | None = None
    schema_version: Literal[1] = 1
