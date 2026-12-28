"""Provider contract for decisions."""

from abc import ABC, abstractmethod

from .IDecision import IDecision
from .IDecisionObservation import IDecisionObservation


class IDecisionProvider(ABC):
    """Propose decisions without executing side effects."""

    @abstractmethod
    async def decide(
        self, observation: IDecisionObservation
    ) -> IDecision | None: ...
