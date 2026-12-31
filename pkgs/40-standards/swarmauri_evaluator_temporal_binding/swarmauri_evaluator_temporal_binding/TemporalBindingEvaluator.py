from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
import re


def literal(x):
    if not isinstance(x, str) or not x.strip():
        raise ValueError("Expected a literal term")
    return r"(?<!\w)" + re.escape(x.strip()) + r"(?!\w)"


@ComponentBase.register_type(
    StructuredEvaluatorBase, "TemporalBindingEvaluator"
)
class TemporalBindingEvaluator(StructuredEvaluatorBase):
    """Check a time phrase against event anchors in one English clause."""

    type: Literal["TemporalBindingEvaluator"] = "TemporalBindingEvaluator"

    def evaluate(
        self, subject, *, anchors, value, relation, allow_bare_weekday=False
    ):
        """Require an explicit time phrase in the anchored event clause."""
        if not isinstance(subject, str) or isinstance(anchors, str):
            raise ValueError("Provide text and separate event anchors")
        terms = tuple(map(literal, anchors))
        if not terms or relation not in (
            "on",
            "by",
            "before",
            "after",
            "in",
            "until",
            "at",
            "within",
        ):
            raise ValueError("Missing anchors or unknown relation")
        if type(allow_bare_weekday) is not bool:
            raise ValueError("Expected boolean shorthand option")
        token = literal(value)
        shorthand = (
            allow_bare_weekday
            and relation == "on"
            and value.lower()
            in (
                "monday",
                "tuesday",
                "wednesday",
                "thursday",
                "friday",
                "saturday",
                "sunday",
            )
        )

        pattern = r"\b(on|by|before|after|in|until|at|within)\s+" + token
        found = False
        for clause in re.split(
            r"[.;!?\n]|\b(?:and|but|while|then)\b", subject, flags=re.I
        ):
            if not all(re.search(t, clause, re.I) for t in terms):
                continue
            if (
                shorthand
                and re.search(token, clause, re.I)
                and not re.search(
                    r"\b(?:not|except|from|since|through|"
                    r"next|last|every|this|each|following|"
                    r"earlier than|prior to|no later than)\s+" + token,
                    clause,
                    re.I,
                )
            ):
                found = True
            for m in re.finditer(pattern, clause, re.I):
                if m[1].lower() != relation or re.search(
                    r"\bnot\s*$", clause[: m.start()], re.I
                ):
                    return "contradicted"
                found = True
        return "preserved" if found else "omitted"
