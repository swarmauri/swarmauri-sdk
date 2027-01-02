from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_evaluator_claim_fidelity import ClaimFidelityEvaluator


@ComponentBase.register_type(
    StructuredEvaluatorBase, "SemanticDependencyEvaluator"
)
class SemanticDependencyEvaluator(StructuredEvaluatorBase):
    """Propagate missing prerequisites through a claim graph."""

    type: Literal["SemanticDependencyEvaluator"] = (
        "SemanticDependencyEvaluator"
    )

    def evaluate(self, subject, *, requires):
        """Evaluate a directed acyclic graph of required evidence."""
        if (
            not isinstance(subject, dict)
            or not subject
            or not isinstance(requires, dict)
            or not requires.keys() <= subject.keys()
        ):
            raise ValueError("Invalid evidence graph")
        if any(
            not isinstance(k, str) or not k.strip() or type(v) is not bool
            for k, v in subject.items()
        ):
            raise ValueError("Expected named boolean evidence")
        visiting = set()
        kept = {}

        def visit(node):
            if node in kept:
                return kept[node]
            if node in visiting:
                raise ValueError("Cyclic requirement")
            visiting.add(node)
            deps = requires.get(node, ())
            if not isinstance(deps, (tuple, list)) or any(
                not isinstance(d, str) or d not in subject for d in deps
            ):
                raise ValueError("Unknown or malformed prerequisite")
            results = [visit(d) for d in deps]
            visiting.remove(node)
            kept[node] = subject[node] and all(results)
            return kept[node]

        return ClaimFidelityEvaluator().evaluate(
            {k: "preserved" if visit(k) else "omitted" for k in subject}
        )
