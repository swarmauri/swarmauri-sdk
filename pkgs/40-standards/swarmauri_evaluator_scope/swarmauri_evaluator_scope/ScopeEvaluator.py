from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
import re


def terms(*words):
    if any(not isinstance(w, str) or not w.strip() for w in words):
        raise ValueError("Expected nonempty terms")
    return tuple(re.escape(w.lower()) for w in words)


def verdict(labels):
    if not labels:
        return "omitted"
    return "preserved" if all(labels) else "contradicted"


@ComponentBase.register_type(StructuredEvaluatorBase, "ScopeEvaluator")
class ScopeEvaluator(StructuredEvaluatorBase):
    """Verify one free benefit per specified entitlement unit."""

    type: Literal["ScopeEvaluator"] = "ScopeEvaluator"

    def evaluate(self, subject, *, item, benefit):
        item, benefit = terms(item, benefit)
        pattern = (
            r"\b(one|1|two|2|unlimited|\d+)\s+free\s+"
            + benefit
            + r"s?\s*(?:per\s+|/\s*|for each\s+)([\w-]+)"
        )
        return verdict(
            [
                m[1] in ("one", "1")
                and m[2] == item.replace("\\", "")
                and not re.search(
                    r"\b(?:not|no|at least)\s*$", subject[: m.start()], re.I
                )
                for m in re.finditer(pattern, subject.lower())
            ]
        )
