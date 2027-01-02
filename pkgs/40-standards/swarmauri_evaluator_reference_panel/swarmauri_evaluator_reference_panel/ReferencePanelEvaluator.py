from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class Panel:
    fingerprint: str
    tasks: tuple
    revision: str
    rubric: str
    unit: str
    split: str
    payload: str

    def validate(self, observations, fingerprint):
        if (
            set(observations) != set(self.tasks)
            or self.fingerprint != fingerprint
        ):
            raise ValueError("Mismatched task IDs or reference definition")
        return True

    def require_disjoint(self, other):
        old = json.loads(self.payload)["references"]
        new = json.loads(other.payload)["references"]
        if set(old) & set(new) or {v["target"] for v in old.values()} & {
            v["target"] for v in new.values()
        }:
            raise ValueError("Repeated task or target in holdout")
        return True


@ComponentBase.register_type(
    StructuredEvaluatorBase, "ReferencePanelEvaluator"
)
class ReferencePanelEvaluator(StructuredEvaluatorBase):
    """Freeze versioned references and reject mismatched panels."""

    type: Literal["ReferencePanelEvaluator"] = "ReferencePanelEvaluator"

    def evaluate(self, subject, *, revision, rubric, unit, split):
        if not subject or any(
            not isinstance(k, str) or not k.strip()
            for k in (*subject, revision, rubric, unit, split)
        ):
            raise ValueError("Expected named tasks and explicit metadata")
        for anchors in subject.values():
            if set(anchors) != {
                "target",
                "verbose",
                "conventional",
                "overcompressed",
            } or any(
                not isinstance(v, str) or not v.strip()
                for v in anchors.values()
            ):
                raise ValueError("Four nonempty reference texts required")
        payload = json.dumps(
            dict(
                references=subject,
                revision=revision,
                rubric=rubric,
                unit=unit,
                split=split,
            ),
            sort_keys=True,
            ensure_ascii=False,
            separators=(",", ":"),
        )
        return Panel(
            sha256(payload.encode()).hexdigest(),
            tuple(sorted(subject)),
            revision,
            rubric,
            unit,
            split,
            payload,
        )
