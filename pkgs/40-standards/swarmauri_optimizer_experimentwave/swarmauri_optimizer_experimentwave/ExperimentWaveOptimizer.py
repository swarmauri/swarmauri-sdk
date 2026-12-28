from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.optimizers.OptimizerBase import OptimizerBase
from math import comb
from itertools import combinations


@ComponentBase.register_type(OptimizerBase, "ExperimentWaveOptimizer")
class ExperimentWaveOptimizer(OptimizerBase):
    """Maximize distinct gains minus cost across compatible
    resource bounded experiments."""

    type: Literal["ExperimentWaveOptimizer"] = "ExperimentWaveOptimizer"

    def optimize(self, candidates, *, values, workers, token_budget=0):
        def count(v):
            if type(v) is not int or v < 0:
                raise ValueError("Expected nonnegative integer")
            return v

        if not count(workers):
            raise ValueError("No workers")
        count(token_budget)
        for v in values.values():
            count(v)
        rows = {}
        for key, r in candidates.items():
            gains = set(r["gains"])
            reads = set(r.get("reads", ()))
            writes = set(r.get("writes", ()))
            tokens = count(r.get("tokens", 0))
            cost = count(r.get("cost", 0))
            duration = count(r.get("duration", 1))
            if (
                tokens <= token_budget
                and sum(values.get(k, 0) for k in gains) > cost
            ):
                rows[key] = (gains, reads, writes, tokens, cost, duration)
        width = min(workers, len(rows))
        size = 0
        for i in range(1, width + 1):
            size += comb(len(rows), i)
            if size > 250000:
                raise ValueError("Narrow the search space")
        best = (0, 0, 0, 0)
        selected = ()
        for i in range(1, width + 1):
            for keys in combinations(sorted(rows), i):
                group = [rows[k] for k in keys]
                tokens = sum(r[3] for r in group)
                if tokens > token_budget or any(
                    a[2] & (b[1] | b[2]) or b[2] & a[1]
                    for a, b in combinations(group, 2)
                ):
                    continue
                gains = set.union(*(r[0] for r in group))
                net = sum(values.get(k, 0) for k in gains) - sum(
                    r[4] for r in group
                )
                rank = (net, -max(r[5] for r in group), -tokens, -i)
                if rank > best:
                    best, selected = rank, keys
        return dict(
            method="exact",
            selected=selected,
            net=best[0],
            duration=-best[1],
            tokens=-best[2],
        )
