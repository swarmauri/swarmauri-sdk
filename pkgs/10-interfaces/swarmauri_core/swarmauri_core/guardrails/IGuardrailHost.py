"""Policy evaluation and enforcement on a guarded component."""

from abc import ABC, abstractmethod

from .IGuardrailContext import IGuardrailContext
from .IGuardrailResult import IGuardrailResult


class IGuardrailHost(ABC):
    """Apply the host's configured guardrails to an operation context."""

    @abstractmethod
    def evaluate_guardrails(
        self, context: IGuardrailContext
    ) -> IGuardrailResult:
        """Return the policy decision for this operation."""

    @abstractmethod
    def enforce_guardrails(self, context: IGuardrailContext) -> None:
        """Raise if the policy blocks the operation."""

    @abstractmethod
    async def aevaluate_guardrails(
        self, context: IGuardrailContext
    ) -> IGuardrailResult:
        """Return the policy decision asynchronously."""

    @abstractmethod
    async def aenforce_guardrails(self, context: IGuardrailContext) -> None:
        """Raise asynchronously if the policy blocks the operation."""
