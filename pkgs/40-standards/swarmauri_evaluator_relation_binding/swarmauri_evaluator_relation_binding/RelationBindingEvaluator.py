from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
import re
from swarmauri_evaluator_relation import Relation, RelationEvaluator


def term(x):
    if not isinstance(x, str) or not x.strip():
        raise ValueError("Empty role")
    return r"\b" + re.escape(x.casefold()) + r"\b"


def coverage(text, included, excluded):
    if included.casefold() == excluded.casefold():
        raise ValueError("Distinct objects required")
    want = [
        Relation("offer", "covers", included),
        Relation("offer", "covers", excluded, False),
    ]
    got = set()
    for obj in (included, excluded):
        x = term(obj)
        for clause in re.split(r"[.;,\n]|\b(?:but|and)\b", text):
            if not re.search(x, clause):
                continue
            if re.search(r"\b(?:not|never)\s+exclud\w*\b", clause):
                got.add(Relation("offer", "covers", obj))
                continue
            if re.search(
                r"\bno\s+(?:extra\s+)?"
                + x
                + r"\s+(?:cost|fee|charge|duty)s?\b|"
                + x
                + r"\s+(?:is\s+)?(?:free|waived|costs? nothing|"
                r"at no charge)\b|\bno (?:cost|charge|fee) for " + x,
                clause,
            ):
                got.add(Relation("offer", "free", obj))
                continue
            if re.search(
                r"\b(?:not|no|without|excluding|excludes?|excluded|except|never)\b|n't",
                clause,
            ):
                got.add(Relation("offer", "covers", obj, False))
            elif re.search(r"\b(?:includ\w*|cover\w*|with)\b", clause):
                got.add(Relation("offer", "covers", obj))
    return want, got


def roles(text, actor, action, recipient, theme, modality):
    if actor.casefold() == recipient.casefold():
        raise ValueError("Distinct parties required")
    if modality not in ("must", "may", "must not", "fact"):
        raise ValueError("Invalid modality")

    def fact(a, b, m):
        return Relation(
            a, action, b, m != "must not", (("theme", theme), ("mode", m))
        )

    want = [fact(actor, recipient, modality)]
    got = set()
    verbs = {
        "send": "sent",
        "give": "given",
        "pay": "paid",
        "return": "returned",
        "transfer": "transferred",
        "deliver": "delivered",
        "lend": "lent",
        "forward": "forwarded",
        "issue": "issued",
    }
    if action not in verbs:
        raise ValueError("Unsupported transfer verb")
    verb = r"\b(?:" + action + r"s?|" + verbs[action] + r")\b"
    for c in re.split(r"[.;\n]|\b(?:but|while)\b", text):
        if not re.search(term(theme), c):
            continue
        if re.search(r"\b(?:did not|does not|not required to|need not)\b", c):
            got.add(Relation(actor, action, recipient, False))
            continue
        mode = (
            "must not"
            if re.search(
                r"\b(?:must not|never|cannot|may not|do not|shall not)\b", c
            )
            else "must"
            if re.search(r"\b(?:must|shall|needs? to|required to|has to)\b", c)
            else "may"
            if re.search(r"\b(?:may|can|allowed to)\b", c)
            else "fact"
        )
        for a, b in ((actor, recipient), (recipient, actor)):
            x, y = term(a), term(b)
            active = x + r".*?" + verb + r".*?" + y
            passive = verb + r".*?\bto " + y + r".*?\bby " + x
            if re.search(active, c) or re.search(passive, c):
                got.add(fact(a, b, mode))
    return want, got


@ComponentBase.register_type(
    StructuredEvaluatorBase, "RelationBindingEvaluator"
)
class RelationBindingEvaluator(StructuredEvaluatorBase):
    """Check English coverage and directed transfer relationships."""

    type: Literal["RelationBindingEvaluator"] = "RelationBindingEvaluator"

    def evaluate(self, subject, *, kind, **spec):
        if not isinstance(subject, str):
            raise ValueError("Expected text")
        parser = {"coverage": coverage, "transfer": roles}.get(kind)
        if not parser:
            raise ValueError("Unknown relation family")
        want, got = parser(subject.casefold(), **spec)
        return RelationEvaluator().evaluate(
            got, required=want, asymmetric=[r.predicate for r in want]
        )
