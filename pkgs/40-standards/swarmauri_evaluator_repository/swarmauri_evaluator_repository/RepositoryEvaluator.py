from swarmauri_core.evaluator_results.IEvaluationResult import (
    IEvaluationResult,
)
from swarmauri_core.evaluators.subjects import (
    RepositorySnapshot as CoreRepositorySnapshot,
)
import swarmauri_evaluationrecords_default as default_records
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.CompositeEvaluatorBase import (
    CompositeEvaluatorBase,
)
from swarmauri_core.evaluators.IRepositoryEvaluator import IRepositoryEvaluator
from swarmauri_evaluationrecords_default import (
    CheckResult,
    Expectation,
    EvaluationObservation as Observation,
    Evidence,
)


@ComponentBase.register_type(StructuredEvaluatorBase, "RepositoryEvaluator")
class RepositoryEvaluator(IRepositoryEvaluator, CompositeEvaluatorBase):
    """Check required files in a supplied repository snapshot and
    distinguish partial scans."""

    records = default_records
    type: Literal["RepositoryEvaluator"] = "RepositoryEvaluator"

    def evaluate(
        self, subject: CoreRepositorySnapshot, **kwargs
    ) -> IEvaluationResult:
        rows = []
        for name in sorted(subject.required):
            present = name in subject.files
            known = present or subject.complete
            outcome = "pass" if present else ("fail" if known else "unknown")
            evidence = Evidence(
                name,
                subject.context.subject.revision,
                "inventory",
                "observed" if known else "unavailable",
            )
            rows.append(
                CheckResult(
                    Expectation(name, "present", "inventory"),
                    outcome,
                    "file presence",
                    Observation(outcome, evidence),
                )
            )
        return self.aggregate(subject.context, rows)
