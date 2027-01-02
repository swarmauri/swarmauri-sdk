from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
import re
from swarmauri_evaluator_argument_structure import ArgumentStructureEvaluator


@ComponentBase.register_type(
    StructuredEvaluatorBase, "ChannelBindingEvaluator"
)
class ChannelBindingEvaluator(StructuredEvaluatorBase):
    """Check the delivery method of a directed transfer."""

    type: Literal["ChannelBindingEvaluator"] = "ChannelBindingEvaluator"

    def evaluate(self, subject, *, event, channel):
        """Bind a transmission method or delivery modifier to an action."""
        if not isinstance(channel, str) or not channel.strip():
            raise ValueError("Provide a literal channel")
        name = channel.casefold().strip()
        if name in {
            "privately",
            "online",
            "securely",
            "digitally",
            "electronically",
        }:
            pattern = r"\b" + re.escape(name) + r"\b"
        else:
            noun = (
                r"e-?mail" if name in ("email", "e-mail") else re.escape(name)
            )
            pattern = (
                r"\b(?:by|via|through|using|in|over)\s+(?:the\s+)?"
                + noun
                + r"(?!\w)"
            )
        found = False
        for claim, c in ArgumentStructureEvaluator().clauses(subject, **event):
            if claim.subject != event["actor"]:
                continue
            for m in re.finditer(pattern, c):
                if re.search(
                    r"\b(?:not|except|never|without|instead of)\s*$",
                    c[: m.start()],
                ):
                    return "contradicted"
                found = True
        return "preserved" if found else "omitted"
