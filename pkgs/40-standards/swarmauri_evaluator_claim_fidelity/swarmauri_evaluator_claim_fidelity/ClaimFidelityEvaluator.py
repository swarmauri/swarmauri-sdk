from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from dataclasses import dataclass
from swarmauri_measurement_semantic_retention import (
    SemanticRetentionMeasurement,
)


@dataclass(frozen=True)
class Fidelity:
    retained: tuple
    retention: float
    omitted: tuple
    contradicted: tuple
    unknown: tuple
    unsupported: tuple
    passed: bool


@ComponentBase.register_type(StructuredEvaluatorBase, "ClaimFidelityEvaluator")
class ClaimFidelityEvaluator(StructuredEvaluatorBase):
    """Score annotated claims and flag unsupported additions."""

    type: Literal["ClaimFidelityEvaluator"] = "ClaimFidelityEvaluator"

    def evaluate(
        self, subject, *, required=None, unsupported=(), weights=None
    ):
        ids = tuple(subject if required is None else required)
        if not ids or len(set(ids)) != len(ids) or set(subject) != set(ids):
            raise ValueError("Require exactly one judgment per claim")
        if any(
            v not in ("preserved", "omitted", "contradicted", "unknown")
            for v in subject.values()
        ):
            raise ValueError("Unknown claim label")
        if isinstance(unsupported, str):
            raise ValueError("Supply a sequence of statements")
        extra = tuple(unsupported)
        if any(not isinstance(v, str) or not v.strip() for v in extra):
            raise ValueError("Invalid unsupported statement")

        def group(label):
            return tuple(k for k in ids if subject[k] == label)

        kept = tuple(subject[k] == "preserved" for k in ids)
        score = SemanticRetentionMeasurement().evaluate(
            tuple(map(int, kept)), weights
        )
        return Fidelity(
            kept,
            score,
            group("omitted"),
            group("contradicted"),
            group("unknown"),
            extra,
            all(kept) and not extra,
        )
