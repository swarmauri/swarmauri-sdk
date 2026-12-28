from typing import Literal
from pydantic import Field
from swarmauri_core.evolution_strategies import IEvolutionStrategy
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class EvolutionStrategyBase(IEvolutionStrategy, ComponentBase):
    resource: str = Field(
        default=ResourceTypes.EVOLUTIONSTRATEGY.value, frozen=True
    )
    type: Literal["EvolutionStrategyBase"] = "EvolutionStrategyBase"
