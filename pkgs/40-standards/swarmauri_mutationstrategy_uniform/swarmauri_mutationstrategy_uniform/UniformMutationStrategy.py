from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mutation_strategies.MutationStrategyBase import (
    MutationStrategyBase,
)
from swarmauri_base.programs.variation import Plan, Batch, vary, Option
from random import Random


@ComponentBase.register_type(MutationStrategyBase, "UniformMutationStrategy")
class UniformMutationStrategy(MutationStrategyBase[Plan, Batch]):
    """Generate distinct offspring using uniform allocation."""

    type: Literal["UniformMutationStrategy"] = "UniformMutationStrategy"

    def generate(self, request: Plan) -> Batch:
        def choose(rng: Random, opts: list[Option], n: int) -> list[Option]:
            rng.shuffle(opts)
            return [opts[i % len(opts)] for i in range(n)]

        return vary(request, choose)
