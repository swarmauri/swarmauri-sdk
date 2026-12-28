from swarmauri_base.ComponentBase import ComponentBase
from types import ModuleType
from typing import ClassVar
from collections import Counter
from swarmauri_core.evaluators import ICompositeEvaluator
from swarmauri_core.evaluator_results import IEvaluationResult
from .StructuredEvaluatorBase import StructuredEvaluatorBase


def leaves(rows):
    for child in rows:
        if isinstance(child, IEvaluationResult):
            yield from leaves(child.children)
        else:
            yield child


@ComponentBase.register_model()
class CompositeEvaluatorBase(ICompositeEvaluator, StructuredEvaluatorBase):
    """Preserve leaf outcomes and apply mandatory criteria before scores."""

    # Concrete evaluators supply constructors, keeping layer 20 independent
    # of any particular distribution of evaluation records.
    records: ClassVar[ModuleType]

    @classmethod
    def aggregate(cls, context, children):
        children = tuple(children)
        rows = list(leaves(children))
        counts = Counter(row.outcome for row in rows)
        applicable = [r for r in rows if r.outcome != "not_applicable"]

        def reliable(row):
            evidence = row.observation.evidence
            return (
                evidence.level in {"observed", "verified"}
                and evidence.revision == context.subject.revision
            )

        known = sum(
            r.outcome in {"pass", "fail"} and reliable(r) for r in applicable
        )
        required = [r for r in applicable if r.criterion.mandatory]
        if any(r.outcome == "fail" and reliable(r) for r in required):
            verdict = "blocked"
        elif not required:
            verdict = "not_applicable"
        elif any(r.outcome != "pass" or not reliable(r) for r in required):
            verdict = "indeterminate"
        else:
            verdict = "ready"
        return cls.records.EvaluationResult(
            context,
            verdict,
            children,
            dict(counts),
            known / len(applicable) if applicable else None,
        )
