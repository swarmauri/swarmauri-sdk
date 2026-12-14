from abc import ABC, abstractmethod
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class GuardrailContext:
    """An operation and optional inputs, outputs and policy-specific data."""

    operation: str
    input: Any = None
    output: Any = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.operation, str) or not self.operation.strip():
            raise ValueError("operation must be a nonempty string")
        if not isinstance(self.metadata, Mapping):
            raise TypeError("metadata must be a mapping")


@dataclass(frozen=True)
class GuardrailResult:
    """A decision and optional diagnostic information. Inspect allowed explicitly."""

    allowed: bool
    reason: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.allowed, bool):
            raise TypeError("allowed must be a boolean")

    def __bool__(self) -> bool:
        return self.allowed


class IGuardrail(ABC):
    """Check a proposed operation without consuming resources."""

    @abstractmethod
    def evaluate(self, context: GuardrailContext) -> GuardrailResult:
        """Report whether the operation is permitted."""
