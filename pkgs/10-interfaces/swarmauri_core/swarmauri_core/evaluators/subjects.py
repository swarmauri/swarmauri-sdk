"""Subject contracts for structured evaluations."""

from typing import Protocol
from swarmauri_core.evaluator_results import (
    ICheckResult,
    IEvaluationContext,
    IEvaluationResult,
)

EvaluationReport = IEvaluationResult


class RepositorySnapshot(Protocol):
    context: IEvaluationContext
    required: frozenset[str]
    files: frozenset[str]
    complete: bool


class Candidate(Protocol):
    context: IEvaluationContext
    checks: tuple[ICheckResult, ...]
