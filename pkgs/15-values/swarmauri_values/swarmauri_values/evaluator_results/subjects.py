from dataclasses import dataclass

from .CheckResult import CheckResult
from .EvaluationContext import EvaluationContext
from .EvaluationResult import EvaluationResult

EvaluationReport = EvaluationResult


@dataclass(frozen=True)
class RepositorySnapshot:
    context: EvaluationContext
    required: frozenset[str]
    files: frozenset[str]
    complete: bool = True

    def __post_init__(self):
        if (
            not self.required
            or type(self.complete) is not bool
            or not all(
                isinstance(name, str) and name.strip()
                for name in self.required | self.files
            )
        ):
            raise ValueError("Expected named files and explicit coverage")


@dataclass(frozen=True)
class Candidate:
    context: EvaluationContext
    checks: tuple[CheckResult, ...]

    def __post_init__(self):
        if not self.checks or len(
            {row.criterion.id for row in self.checks}
        ) != len(self.checks):
            raise ValueError("Require uniquely identified candidate checks")
