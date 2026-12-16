"""Consult decision providers in priority order until one proposes an action."""

from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.decisions import DecisionProviderBase
from swarmauri_core.decisions import IDecisionProvider


@ComponentBase.register_type(DecisionProviderBase, "CompositeDecisionProvider")
class CompositeDecisionProvider(DecisionProviderBase):
    """Consult decision providers in priority order until one proposes an action."""

    type: Literal["CompositeDecisionProvider"] = "CompositeDecisionProvider"
    providers: tuple[IDecisionProvider, ...] = Field(
        min_length=1, exclude=True, repr=False
    )

    async def decide(self, observation):
        for provider in self.providers:
            decision = await provider.decide(observation)
            if decision is not None:
                return decision
        return None
