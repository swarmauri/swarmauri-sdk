from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mutation_strategies.MutationStrategyBase import (
    MutationStrategyBase,
)
from swarmauri_base.programs.variation import Plan, Batch, vary, Option
from random import Random


@ComponentBase.register_type(
    MutationStrategyBase, "FailureDirectedMutationStrategy"
)
class FailureDirectedMutationStrategy(MutationStrategyBase[Plan, Batch]):
    """Generate distinct offspring using failure directed allocation."""

    type: Literal["FailureDirectedMutationStrategy"] = (
        "FailureDirectedMutationStrategy"
    )

    def generate(self, request: Plan) -> Batch:
        def choose(rng: Random, opts: list[Option], n: int) -> list[Option]:
            return sorted(opts, key=lambda opt: -opt.failures)[:n]

        return vary(request, choose)
