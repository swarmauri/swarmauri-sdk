from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
import re
from swarmauri_evaluator_relation import Relation, RelationEvaluator

FORMS = {
    "send": ("sent", "sent"),
    "lend": ("lent", "lent"),
    "issue": ("issued", "issued"),
    "pay": ("paid", "paid"),
    "return": ("returned", "returned"),
    "transfer": ("transferred", "transferred"),
    "deliver": ("delivered", "delivered"),
    "forward": ("forwarded", "forwarded"),
    "give": ("gave", "given"),
}


def term(x):
    if not isinstance(x, str) or not x.strip():
        raise ValueError("Empty argument")
    return r"\b" + re.escape(x.strip().casefold()) + r"\b"


def matches(clause, a, b, action, theme):
    x, y, z = term(a), term(b), term(theme)
    past, part = FORMS[action]
    verb = r"\b(?:" + action + "s?|" + past + r")\b"
    item = r"\s+(?:(?:the|an?|this|his|her|their)\s+)?(?:revised\s+)?" + z
    gap = (
        r"\s+(?:(?:must|may|not|shall|never|can|"
        r"cannot|has|had|is|was|required|allowed|to|needs|"
        r"permitted|will|did|mustn't|can't)\s+)*"
    )
    active = x + gap + verb
    passive = r"\b" + part + r"\s+to\s+" + y + r"\s+by\s+" + x
    return any(
        re.search(p, clause)
        for p in (
            active + item + r"\s+to\s+" + y,
            active + r"\s+" + y + item,
            z + gap + r"(?:(?:be|been|were)\s+)?" + passive,
            y
            + gap
            + r"(?:(?:be|been|were)\s+)?"
            + part
            + item
            + r"\s+by\s+"
            + x,
        )
    )


@ComponentBase.register_type(
    StructuredEvaluatorBase, "ArgumentStructureEvaluator"
)
class ArgumentStructureEvaluator(StructuredEvaluatorBase):
    """Evaluate directed English transfer arguments."""

    type: Literal["ArgumentStructureEvaluator"] = "ArgumentStructureEvaluator"

    def clauses(self, subject, *, actor, recipient, action, theme):
        """Yield directed claims with their matched evidence clauses."""
        if (
            not isinstance(subject, str)
            or action not in FORMS
            or term(actor) == term(recipient)
        ):
            raise ValueError("Expected distinct parties and supported verb")
        term(theme)
        result = []
        for c in re.split(
            r"[.;!?\n]|\b(?:but|while|and)\b", subject.casefold()
        ):
            for a, b in ((actor, recipient), (recipient, actor)):
                if matches(c, a, b, action, theme):
                    result.append(
                        (
                            Relation(
                                a, action, b, qualifiers=(("theme", theme),)
                            ),
                            c,
                        )
                    )
        return result

    def evaluate(self, subject, *, actor, recipient, action, theme):
        pairs = self.clauses(
            subject,
            actor=actor,
            recipient=recipient,
            action=action,
            theme=theme,
        )
        required = Relation(
            actor, action, recipient, qualifiers=(("theme", theme),)
        )
        return RelationEvaluator().evaluate(
            [a for a, _ in pairs], required=[required], asymmetric=[action]
        )
