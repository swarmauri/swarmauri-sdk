from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evolution.EvolutionEngineBase import EvolutionEngineBase
from swarmauri_base.evolution.session import Step, State, advance


@ComponentBase.register_type(EvolutionEngineBase, "SteadyStateEvolution")
class SteadyStateEvolution(EvolutionEngineBase[Step, State]):
    """Advance a steady state search at a reproducible evaluation
    boundary."""

    type: Literal["SteadyStateEvolution"] = "SteadyStateEvolution"

    def step(self, request: Step) -> State:
        return advance(request, True)
