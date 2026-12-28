from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers.OptimizerBase import OptimizerBase
from swarmauri_base.knowledge_archives.observations import aligned, passed
from swarmauri_optimizer_weightedsetcover import WeightedSetCoverOptimizer


@ComponentBase.register_type(OptimizerBase, "ReconciliationOptimizer")
class ReconciliationOptimizer(OptimizerBase):
    """Cover observed failures using only independently verified
    reference successes."""

    type: Literal["ReconciliationOptimizer"] = "ReconciliationOptimizer"

    def optimize(self, candidates, *, target, verified, costs=None):
        aligned([target, *candidates.values()])
        if verified.keys() - candidates.keys():
            raise ValueError("Unexpected reference")
        refs = {
            k: passed(v) & set(verified.get(k, ()))
            for k, v in candidates.items()
        }
        plan = WeightedSetCoverOptimizer().optimize(
            refs,
            universe={k for k, v in target.items() if v is False},
            costs=costs,
        )
        return dict(**plan, verify={k for k, v in target.items() if v is None})
