from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evolution_strategies.EvolutionStrategyBase import (
    EvolutionStrategyBase,
)
from itertools import islice
from swarmauri_evaluator_preservation import PreservationEvaluator
from swarmauri_base.knowledge_archives.observations import aligned


@ComponentBase.register_type(
    EvolutionStrategyBase, "DeterministicFirstEvolutionStrategy"
)
class DeterministicFirstEvolutionStrategy(EvolutionStrategyBase):
    """Search finite edits before requesting one optional batch of
    proposals and repairs."""

    type: Literal["DeterministicFirstEvolutionStrategy"] = (
        "DeterministicFirstEvolutionStrategy"
    )

    def evolve(
        self,
        parent,
        baseline,
        evaluate,
        *,
        candidates=(),
        limit,
        propose=None,
        neighbors=None,
    ):
        if type(limit) is not int or limit < 0:
            raise ValueError("Expected a nonnegative limit")
        aligned([baseline])
        if None in baseline.values():
            raise ValueError("Verify baseline first")
        best = parent
        scores = dict(baseline)
        tried = {parent}
        attempts = []
        policy = PreservationEvaluator()

        def visit(edits, phase):
            nonlocal best, scores
            stream = iter(edits)
            while len(attempts) < limit and not all(scores.values()):
                try:
                    edit = next(stream)
                except StopIteration:
                    break
                if edit in tried:
                    continue
                tried.add(edit)
                row = dict(evaluate(edit))
                decision = policy.evaluate([scores, row])
                attempts.append(
                    dict(
                        edit=edit,
                        phase=phase,
                        lost=sorted(decision["regressions"]),
                        passed=sum(v is True for v in row.values()),
                        accepted=decision["accepted"],
                    )
                )
                if decision["accepted"]:
                    best, scores = edit, row

        visit(candidates, "enumeration")
        requested = (
            propose is not None
            and not all(scores.values())
            and len(attempts) < limit
        )
        if requested:
            seeds = tuple(
                islice(
                    propose(
                        best, tuple(k for k, v in scores.items() if not v)
                    ),
                    limit - len(attempts),
                )
            )
            visit(seeds, "model")
            if (
                neighbors
                and not all(scores.values())
                and len(attempts) < limit
            ):
                visit(neighbors(seeds), "repair")
        return dict(
            selected=best,
            checks=scores,
            attempts=attempts,
            requested=requested,
        )
