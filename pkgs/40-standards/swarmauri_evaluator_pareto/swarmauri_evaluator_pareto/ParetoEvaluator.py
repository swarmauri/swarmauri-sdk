from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from dataclasses import dataclass
from swarmauri_measurement_pareto_dominance import ParetoDominanceMeasurement


@dataclass(frozen=True)
class Frontier:
    members: tuple
    excluded: tuple
    dominated_by: dict


@ComponentBase.register_type(StructuredEvaluatorBase, "ParetoEvaluator")
class ParetoEvaluator(StructuredEvaluatorBase):
    """Find all nondominated feasible candidates."""

    type: Literal["ParetoEvaluator"] = "ParetoEvaluator"

    def evaluate(self, subject, *, directions, eligible=None) -> Frontier:
        if not subject:
            raise ValueError("Empty population")
        if eligible is None:
            eligible = dict.fromkeys(subject, True)
        if set(eligible) != set(subject) or any(
            type(v) is not bool for v in eligible.values()
        ):
            raise ValueError("One eligibility flag per candidate required")
        dominates = ParetoDominanceMeasurement().evaluate
        for row in subject.values():
            dominates(row, row, directions)
        valid = {k: v for k, v in subject.items() if eligible[k]}
        blockers = {
            k: tuple(
                j
                for j, b in valid.items()
                if j != k and dominates(b, a, directions)
            )
            for k, a in valid.items()
        }
        return Frontier(
            tuple(k for k in valid if not blockers[k]),
            tuple(k for k in subject if not eligible[k]),
            blockers,
        )
