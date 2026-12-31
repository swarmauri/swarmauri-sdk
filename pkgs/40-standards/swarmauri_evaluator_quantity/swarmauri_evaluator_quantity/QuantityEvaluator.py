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


@ComponentBase.register_type(StructuredEvaluatorBase, "QuantityEvaluator")
class QuantityEvaluator(StructuredEvaluatorBase):
    """Check exact counts and lower or upper bounds in English."""

    type: Literal["QuantityEvaluator"] = "QuantityEvaluator"

    def evaluate(self, subject, *, value, unit, relation="exact"):
        if (
            type(value) is not int
            or value < 0
            or relation not in ("min", "max", "exact")
        ):
            raise ValueError("Invalid count specification")
        (unit,) = terms(unit)
        pattern = r"(?<![\w.,+-])(?P<num>\d+)(?P<plus>\+?)\s+" + unit + r"\b"
        labels = []
        for m in re.finditer(pattern, subject, re.I):
            left = subject[: m.start()].lower()
            actual = "exact"
            if (
                re.search(
                    r"\b(?:at least|minimum(?: of)?|no fewer than)\s*$|>=\s*$",
                    left,
                )
                or m["plus"]
            ):
                actual = "min"
            elif re.search(
                r"\b(?:at most|maximum(?: of)?|up to|no more than)\s*$|<=\s*$",
                left,
            ):
                actual = "max"
            elif re.search(
                r"\b(?:not|almost|over|about|around|roughly|approximately|than|nearly)\s*$|[~<>]\s*$",
                left,
            ):
                actual = "other"
            labels.append(int(m["num"]) == value and actual == relation)
        return verdict(labels)
