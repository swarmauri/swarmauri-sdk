from abc import ABC, abstractmethod

from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult


class IGuard(ABC):
    """Coordinate policies for a single operation."""

    @abstractmethod
    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        """Evaluate without consuming quotas."""

    @abstractmethod
    def enforce(self, context: IGuardrailContext) -> None:
        """Claim admission or raise on rejection."""

    @abstractmethod
    async def aevaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        pass

    @abstractmethod
    async def aenforce(self, context: IGuardrailContext) -> None:
        pass
