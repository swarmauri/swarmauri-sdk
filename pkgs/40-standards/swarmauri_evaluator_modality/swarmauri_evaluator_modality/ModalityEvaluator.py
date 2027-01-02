from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
import re

MODES = {
    "must not": r"must not|mustn't|may not|shall not|"
    r"cannot|can't|never|forbidden to|prohibited from",
    "optional": r"need not|not required to|does not have to",
    "must": r"must|shall|needs? to|has to|have to|required to|obliged to",
    "may": r"may|can|allowed to|permitted to",
    "uncertain": r"might|could|possibly|perhaps|should|would",
    "future": r"will|going to",
    "negative": r"did not|does not|do not|didn't|doesn't|don't|not|no",
}
PATTERN = re.compile(
    r"\b(?:" + "|".join(f"({x})" for x in MODES.values()) + r")\b", re.I
)


@ComponentBase.register_type(StructuredEvaluatorBase, "ModalityEvaluator")
class ModalityEvaluator(StructuredEvaluatorBase):
    """Evaluate English clause modality against a required mode."""

    type: Literal["ModalityEvaluator"] = "ModalityEvaluator"

    def classify(self, subject):
        """Classify one clause, preserving unresolved mixed cues."""
        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("Expected a nonempty clause")
        subject = re.sub(
            r"\b(in|by|during|before|after|until|on)\s+may\b",
            r"\1 MONTH",
            subject,
            flags=re.I,
        )
        modes = {
            tuple(MODES)[m.lastindex - 1]
            for m in PATTERN.finditer(subject.replace("’", "'"))
        }
        if not modes:
            return "fact"
        return modes.pop() if len(modes) == 1 else "mixed"

    def evaluate(self, subject, *, expected):
        if expected not in (*MODES, "fact"):
            raise ValueError("Unknown mode")
        return self.classify(subject) == expected
