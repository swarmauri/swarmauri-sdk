from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.knowledge_archives.observations import (
    aligned,
    gaps,
    passed,
)


@ComponentBase.register_type(StructuredEvaluatorBase, "DiscoveryEvaluator")
class DiscoveryEvaluator(StructuredEvaluatorBase):
    """Identify persistent failures and features overrepresented in
    those failures."""

    type: Literal["DiscoveryEvaluator"] = "DiscoveryEvaluator"

    def evaluate(self, history, *, features=None):
        rows = aligned(history)
        failed = gaps(rows)["knowledge"]
        controls = passed(rows[-1])
        leads = {}
        for feature, keys in (features or {}).items():
            keys = set(keys)
            if keys - rows[-1].keys():
                raise ValueError("Unknown criterion")
            hits = keys & failed
            if hits and (
                not controls
                or len(hits) * len(controls)
                > len(keys & controls) * len(failed)
            ):
                leads[feature] = sorted(hits)
        return dict(unresolved=sorted(failed), leads=leads)
