from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mutation_strategies.MutationStrategyBase import (
    MutationStrategyBase,
)
from swarmauri_base.programs.variation import Plan, Batch, vary, Option
from random import Random


@ComponentBase.register_type(MutationStrategyBase, "AdaptiveMutationStrategy")
class AdaptiveMutationStrategy(MutationStrategyBase[Plan, Batch]):
    """Generate distinct offspring using adaptive allocation."""

    type: Literal["AdaptiveMutationStrategy"] = "AdaptiveMutationStrategy"

    def generate(self, request: Plan) -> Batch:
        def choose(rng: Random, opts: list[Option], n: int) -> list[Option]:
            return rng.choices(
                opts,
                weights=[(x.wins + 1) / (x.trials + 2) for x in opts],
                k=n,
            )

        return vary(request, choose)
