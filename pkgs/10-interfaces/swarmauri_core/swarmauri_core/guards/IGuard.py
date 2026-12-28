from abc import ABC, abstractmethod

from swarmauri_core.guardrails import GuardrailContext, GuardrailResult


class IGuard(ABC):
    """Coordinate policies for a single operation."""

    @abstractmethod
    def evaluate(self, context: GuardrailContext) -> GuardrailResult:
        """Evaluate without consuming quotas."""

    @abstractmethod
    def enforce(self, context: GuardrailContext) -> None:
        """Claim admission or raise on rejection."""

    async def aevaluate(self, context: GuardrailContext) -> GuardrailResult:
        return self.evaluate(context)

    async def aenforce(self, context: GuardrailContext) -> None:
        self.enforce(context)
