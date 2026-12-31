from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evolution.EvolutionEngineBase import EvolutionEngineBase
from swarmauri_base.evolution.session import Step, State, advance


@ComponentBase.register_type(EvolutionEngineBase, "GenerationalEvolution")
class GenerationalEvolution(EvolutionEngineBase[Step, State]):
    """Advance a generational search at a reproducible evaluation
    boundary."""

    type: Literal["GenerationalEvolution"] = "GenerationalEvolution"

    def step(self, request: Step) -> State:
        return advance(request, False)
