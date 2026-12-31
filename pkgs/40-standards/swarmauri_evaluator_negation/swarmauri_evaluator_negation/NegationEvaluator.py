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


@ComponentBase.register_type(StructuredEvaluatorBase, "NegationEvaluator")
class NegationEvaluator(StructuredEvaluatorBase):
    """Check opposed inclusion and exclusion claims by object."""

    type: Literal["NegationEvaluator"] = "NegationEvaluator"

    def evaluate(self, subject, *, excluded, included):
        neg, pos = terms(excluded, included)
        if neg == pos:
            raise ValueError("Distinct objects required")

        def polarity(obj):
            seen = set()
            for phrase in re.split(
                r"[.;,\n]|\b(?:but|and)\b", subject.lower()
            ):
                if not re.search(r"\b" + obj + r"\b", phrase):
                    continue
                if re.search(
                    r"\b(?:not|never|no|without|exclud\w*)\b|n't", phrase
                ):
                    seen.add(False)
                elif re.search(r"\b(?:includ\w*|with|covers?)\b", phrase):
                    seen.add(True)
            return seen

        a, b = polarity(neg), polarity(pos)
        if True in a or False in b:
            return "contradicted"
        return "preserved" if a and b else "omitted"
