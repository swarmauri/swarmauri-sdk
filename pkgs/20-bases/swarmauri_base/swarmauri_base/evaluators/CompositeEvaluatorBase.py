from collections import Counter
from swarmauri_core.evaluators import ICompositeEvaluator
from swarmauri_core.evaluator_results import EvaluationResult
from .StructuredEvaluatorBase import StructuredEvaluatorBase


def leaves(rows):
    for child in rows:
        if isinstance(child, EvaluationResult):
            yield from leaves(child.children)
        else:
            yield child


class CompositeEvaluatorBase(StructuredEvaluatorBase, ICompositeEvaluator):
    """Preserve leaf outcomes and apply mandatory criteria before scores."""

    @staticmethod
    def aggregate(context, children):
        children = tuple(children)
        rows = list(leaves(children))
        counts = Counter(row.outcome for row in rows)

        def reliable(row):
            evidence = row.observation.evidence
            return (
                evidence.level in {"observed", "verified"}
                and evidence.revision == context.subject.revision
            )

        applicable = [
            r for r in rows if r.outcome != "not_applicable" or not reliable(r)
        ]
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
        return EvaluationResult(
            context,
            verdict,
            children,
            dict(counts),
            known / len(applicable) if applicable else None,
        )
