from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    passed,
)


@ComponentBase.register_type(StructuredEvaluatorBase, "PreservationEvaluator")
class PreservationEvaluator(StructuredEvaluatorBase):
    """Accept strict gains only when all prior successes and
    required evidence survive."""

    type: Literal["PreservationEvaluator"] = "PreservationEvaluator"

    def evaluate(self, history, *, verified_before=(), verified_after=()):
        old, new = aligned(history)
        a, b = passed(old), passed(new)
        before, after = set(verified_before), set(verified_after)
        if before - a or after - b:
            raise ValueError("Invalid verification claims")
        lost = before - after
        known = None not in old.values() and None not in new.values()
        return dict(
            accepted=known and a < b and not lost,
            gains=b - a,
            regressions=a - b,
            lost_evidence=lost,
        )
