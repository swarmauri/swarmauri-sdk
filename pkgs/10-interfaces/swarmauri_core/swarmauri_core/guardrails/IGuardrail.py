from abc import ABC, abstractmethod
from .IGuardrailContext import IGuardrailContext
from .IGuardrailResult import IGuardrailResult


class IGuardrail(ABC):
    """Check a proposed operation without consuming resources."""

    @abstractmethod
    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        """Report whether the operation is permitted."""
