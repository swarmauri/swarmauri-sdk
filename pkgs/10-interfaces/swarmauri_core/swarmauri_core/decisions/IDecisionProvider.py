"""Provider contract for decisions."""

from abc import ABC, abstractmethod

from .models import Decision, Observation


class IDecisionProvider(ABC):
    """Propose decisions without executing side effects."""

    @abstractmethod
    async def decide(self, observation: Observation) -> Decision | None: ...
