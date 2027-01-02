from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from dataclasses import dataclass
from swarmauri_evaluator_claim_fidelity import ClaimFidelityEvaluator


@dataclass(frozen=True)
class Relation:
    subject: str
    predicate: str
    object: str
    positive: bool = True
    qualifiers: tuple[tuple[str, str], ...] = ()

    def __post_init__(self):
        if type(self.positive) is not bool or any(
            not isinstance(v, str) or not v.strip()
            for v in (self.subject, self.predicate, self.object)
        ):
            raise ValueError("Expected three terms and a polarity")
        pairs = tuple(sorted((k, v) for k, v in self.qualifiers))
        if len(dict(pairs)) != len(pairs) or any(
            not isinstance(v, str) or not v.strip()
            for pair in pairs
            for v in pair
        ):
            raise ValueError("Invalid qualifier bindings")
        object.__setattr__(self, "qualifiers", pairs)


@ComponentBase.register_type(StructuredEvaluatorBase, "RelationEvaluator")
class RelationEvaluator(StructuredEvaluatorBase):
    """Compare directed claims with role and qualifier bindings."""

    type: Literal["RelationEvaluator"] = "RelationEvaluator"

    def evaluate(self, subject, *, required, asymmetric=(), strict=True):
        """Score exact tuples. Undeclared predicates allow both directions."""
        want = tuple(required)
        got = set(subject)
        if (
            not want
            or len(set(want)) != len(want)
            or any(not isinstance(x, Relation) for x in (*want, *got))
            or isinstance(asymmetric, str)
            or type(strict) is not bool
        ):
            raise ValueError("Require unique relations and explicit policy")
        directed = set(asymmetric)
        judgments = {}
        for a in want:

            def conflict(b):
                if b in want or a.predicate != b.predicate:
                    return False
                if (a.subject, a.object) == (b.subject, b.object):
                    overlap = (
                        dict(a.qualifiers).keys() & dict(b.qualifiers).keys()
                    )
                    return a.positive != b.positive or any(
                        dict(a.qualifiers)[k] != dict(b.qualifiers)[k]
                        for k in overlap
                    )
                return (
                    a.predicate in directed
                    and a.positive
                    and b.positive
                    and (a.subject, a.object) == (b.object, b.subject)
                )

            judgments[a] = (
                "contradicted"
                if any(conflict(b) for b in got)
                else "preserved"
                if a in got
                else "omitted"
            )
        extra = sorted(map(repr, got - set(want))) if strict else []
        return ClaimFidelityEvaluator().evaluate(judgments, unsupported=extra)
