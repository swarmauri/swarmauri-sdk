from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
import re


@ComponentBase.register_type(
    StructuredEvaluatorBase, "GrammaticalityEvaluator"
)
class GrammaticalityEvaluator(StructuredEvaluatorBase):
    """Detect local grammatical defects in English edits."""

    type: Literal["GrammaticalityEvaluator"] = "GrammaticalityEvaluator"

    def issues(self, subject, *, actor=None, verb=None):
        """Flag local syntax problems in concise English output."""
        if not isinstance(subject, str):
            raise ValueError("Expected text")
        if (actor is None) != (verb is None):
            raise ValueError("Provide both actor and verb")
        subject = re.sub(
            r"\b(in|by|during|before|after|until|on)\s+may\b",
            r"\1 MONTH",
            subject,
            flags=re.I,
        )
        problems = []
        if not subject.strip():
            problems.append("empty")
        checks = {
            "repeated word": r"\b(\w+)\s+\1\b",
            "dangling function word": r"\b(?:the|an|to|by|of|"
            r"with|must|and|or)\s*(?:[.!?;]|$)",
            "missing predicate": r"\b(?:must|shall|may|can)\s+"
            r"(?:not\s+)?(?:to|by|the|a|an)\b",
        }
        if actor is not None:
            if not all(
                isinstance(x, str) and x.strip() for x in (actor, verb)
            ):
                raise ValueError("Empty syntax cue")
            x, y = re.escape(actor), re.escape(verb)
            checks["bare singular verb"] = rf"\b{x}\s+{y}\b"
            checks["inflected modal complement"] = (
                rf"\b(?:must|may|shall|can)\s+(?:not\s+)?{y}(?:s|ed|ing)\b"
            )
            checks["irregular modal complement"] = (
                r"\b(?:must|may|shall|can)\s+(?:not\s+)?"
                r"(?:gave|given|sent|lent|paid|issued|transferred)\b"
            )
        for reason, pattern in checks.items():
            if re.search(pattern, subject, re.I):
                problems.append(reason)
        return tuple(problems)

    def evaluate(self, subject, **cues):
        return not self.issues(subject, **cues)
