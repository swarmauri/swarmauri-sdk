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


@ComponentBase.register_type(StructuredEvaluatorBase, "AttributionEvaluator")
class AttributionEvaluator(StructuredEvaluatorBase):
    """Check the named speaker and verbatim quoted phrase."""

    type: Literal["AttributionEvaluator"] = "AttributionEvaluator"

    def evaluate(self, subject, *, speaker, quote):
        terms(speaker, quote)
        text = subject.replace(chr(8220), '"').replace(chr(8221), '"')
        quotes = list(re.finditer(r'"([^"\n]+)"', text))
        if not quotes:
            return "omitted"
        labels = []
        for m in quotes:
            left = re.split(r"[.!?\n;]", text[: m.start()])[-1].strip()
            right = re.split(r"[.!?\n;]", text[m.end() :])[0].strip()
            name = r"\b" + re.escape(speaker) + r"\b"
            linked = re.search(name + r"[^:;]{0,90}:?$", left) or re.match(
                r"[, -]*(?:said )?" + name, right
            )
            labels.append(
                bool(linked)
                and m[1] == quote
                and not re.search(r"\b(?:not|never|denies)\b", left, re.I)
            )
        return verdict(labels)
