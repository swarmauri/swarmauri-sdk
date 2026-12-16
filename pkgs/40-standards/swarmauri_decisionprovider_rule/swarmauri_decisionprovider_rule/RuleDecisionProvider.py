"""Select task transitions with ordered rules and deterministic fallback."""

from collections.abc import Callable
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.decisions import DecisionProviderBase
from swarmauri_core.decisions import Decision, Observation


@ComponentBase.register_type(DecisionProviderBase, "RuleDecisionProvider")
class RuleDecisionProvider(DecisionProviderBase):
    """Select task transitions with ordered rules and deterministic fallback."""

    type: Literal["RuleDecisionProvider"] = "RuleDecisionProvider"
    rules: tuple[Callable[[Observation], Decision | None], ...] = Field(
        default=(), exclude=True, repr=False
    )
    fallback: bool = True

    async def decide(self, observation):
        for rule in self.rules:
            proposal = rule(observation)
            if proposal is not None:
                return proposal
        if self.fallback:
            for action in ("complete", "advance", "start"):
                for option in observation.allowed:
                    if option.action == action:
                        return option
            return Decision("wait")
        return None
