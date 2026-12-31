from typing import Literal
from dataclasses import dataclass
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_values.evaluator_results import (
    EvaluationContext,
    EvaluationResult,
    SubjectRef,
    CheckResult,
    EvaluationObservation,
    Expectation,
    Evidence,
)
from swarmauri_measurement_semantic_retention import (
    SemanticRetentionMeasurement,
)
from swarmauri_measurement_information_density import (
    InformationDensityMeasurement,
)


@dataclass(frozen=True)
class Content:
    id: str
    revision: str
    retained: tuple[bool, ...]
    words: int


@ComponentBase.register_type(
    StructuredEvaluatorBase, "ContentEvidenceEvaluator"
)
class ContentEvidenceEvaluator(
    StructuredEvaluatorBase[Content, EvaluationResult]
):
    type: Literal["ContentEvidenceEvaluator"] = "ContentEvidenceEvaluator"
    minimum: float = Field(default=1, ge=0, le=1)

    def evaluate(self, subject: Content) -> EvaluationResult:
        if not subject.retained or any(
            type(v) is not bool for v in subject.retained
        ):
            raise ValueError("Missing retention evidence")
        retention = SemanticRetentionMeasurement().calculate(
            tuple(map(int, subject.retained))
        )
        density = InformationDensityMeasurement().calculate(
            sum(subject.retained), subject.words
        )
        context = EvaluationContext(
            SubjectRef("content", subject.id, subject.revision),
            "retention",
            "review",
            "content",
        )
        passed = retention >= self.minimum
        status = "pass" if passed else "fail"
        check = CheckResult(
            Expectation(
                "retention", f"At least {self.minimum}", "required units"
            ),
            status,
            "Measured annotated units",
            EvaluationObservation(
                str(retention),
                Evidence(
                    subject.id, subject.revision, "annotation", "verified"
                ),
            ),
        )
        return EvaluationResult(
            context,
            "ready" if passed else "blocked",
            (check,),
            {status: 1},
            1.0,
            measurements={"retention": retention, "density": density},
            units={"retention": "fraction", "density": "claims/unit"},
        )
