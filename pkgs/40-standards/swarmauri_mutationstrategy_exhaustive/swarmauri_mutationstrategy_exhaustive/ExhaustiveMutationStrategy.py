from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mutation_strategies.MutationStrategyBase import (
    MutationStrategyBase,
)
from swarmauri_base.programs.variation import Plan, Batch, vary, Option
from random import Random


@ComponentBase.register_type(
    MutationStrategyBase, "ExhaustiveMutationStrategy"
)
class ExhaustiveMutationStrategy(MutationStrategyBase[Plan, Batch]):
    """Generate distinct offspring using exhaustive allocation."""

    type: Literal["ExhaustiveMutationStrategy"] = "ExhaustiveMutationStrategy"

    def generate(self, request: Plan) -> Batch:
        def choose(rng: Random, opts: list[Option], n: int) -> list[Option]:
            return opts

        return vary(request, choose)
