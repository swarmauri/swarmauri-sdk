from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
import re
from swarmauri_evaluator_argument_structure import ArgumentStructureEvaluator


@ComponentBase.register_type(
    StructuredEvaluatorBase, "SpatialBindingEvaluator"
)
class SpatialBindingEvaluator(StructuredEvaluatorBase):
    """Check where an English transfer takes place."""

    type: Literal["SpatialBindingEvaluator"] = "SpatialBindingEvaluator"

    def evaluate(self, subject, *, event, place, relation="at"):
        """Check a spatial role on the directed action in a single clause."""
        if relation not in (
            "at",
            "in",
            "from",
            "to",
            "near",
            "outside",
            "inside",
        ):
            raise ValueError("Unsupported spatial relation")
        if not isinstance(place, str) or not place.strip():
            raise ValueError("Provide a literal place")
        obj = re.escape(place.strip().casefold())
        pattern = (
            r"\b(at|in|from|to|near|outside|inside)\s+(?:the\s+)?"
            + obj
            + r"(?!\w)"
        )
        parser = ArgumentStructureEvaluator()
        found = False
        for claim, c in parser.clauses(subject, **event):
            if claim.subject != event["actor"]:
                continue
            if (
                relation == "at"
                and obj == "backstage"
                and re.search(r"\bbackstage\b", c)
            ):
                if re.search(r"\b(?:not|except|from|to)\s+backstage\b", c):
                    return "contradicted"
                found = True
            for m in re.finditer(pattern, c):
                if m[1] != relation or re.search(
                    r"\b(?:not|except|never)\s*$", c[: m.start()]
                ):
                    return "contradicted"
                found = True
        return "preserved" if found else "omitted"
