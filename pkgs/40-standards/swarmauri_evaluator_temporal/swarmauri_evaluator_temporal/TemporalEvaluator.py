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


@ComponentBase.register_type(StructuredEvaluatorBase, "TemporalEvaluator")
class TemporalEvaluator(StructuredEvaluatorBase):
    """Check hour bounds and direction relative to an event."""

    type: Literal["TemporalEvaluator"] = "TemporalEvaluator"

    def evaluate(self, subject, *, hours, direction, event, bound):
        if (
            type(hours) is not int
            or hours <= 0
            or direction not in ("before", "after")
            or bound not in ("min", "max")
        ):
            raise ValueError("Invalid deadline specification")
        (event,) = terms(event)
        pattern = (
            r"\b(?P<limit>at least|no less than|minimum(?: of)?|"
            r"within|at most|up to|no more than)?\s*"
            r"(?P<n>\d+)\s*(?:hours?|hrs?|h)\s+"
            r"(?P<side>before|after|prior to|following)\s+(?:the )?"
            + event
            + r"\b"
        )
        labels = []
        for m in re.finditer(pattern, subject.lower()):
            side = "before" if m["side"] in ("before", "prior to") else "after"
            upper = m["limit"] in (
                "within",
                "at most",
                "up to",
                "no more than",
            )
            labels.append(
                bool(m["limit"])
                and upper == (bound == "max")
                and int(m["n"]) == hours
                and side == direction
                and not re.search(r"\bnot\s*$", subject[: m.start()], re.I)
            )
        if (
            not labels
            and re.search(
                r"\bwithin\s+\d+\s*(?:hours?|hrs?|h)\b", subject, re.I
            )
            and bound == "min"
        ):
            return "contradicted"
        return verdict(labels)
