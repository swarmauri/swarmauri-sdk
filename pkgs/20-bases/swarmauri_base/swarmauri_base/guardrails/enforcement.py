"""Policy admission shared by agents, model adapters and tool executors."""

from swarmauri_core.guardrails import (
    GuardrailContext,
    GuardrailResult,
    IGuardrail,
)


class GuardrailDenied(PermissionError):
    """An operation was rejected before dispatch."""

    def __init__(self, result: GuardrailResult):
        self.result = result
        super().__init__(result.reason or "Guardrail denied operation")


def enforce(policy: IGuardrail, context: GuardrailContext) -> None:
    """Check first, then claim any admission quota immediately before work."""
    result = policy.evaluate(context)
    if not result.allowed:
        raise GuardrailDenied(result)
    from .GuardrailBase import GuardrailBase

    if isinstance(policy, GuardrailBase):
        policy.claim(context)
