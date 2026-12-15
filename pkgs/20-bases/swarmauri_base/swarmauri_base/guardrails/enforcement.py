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


def evaluate_all(
    policies: tuple[IGuardrail, ...], context: GuardrailContext
) -> GuardrailResult:
    """Reject an unbound operation and stop on the first denial."""
    if not policies:
        return GuardrailResult(False, "No policies configured for operation")
    for policy in policies:
        result = policy.evaluate(context)
        if not result.allowed:
            return result
    return GuardrailResult(True)


def enforce_all(
    policies: tuple[IGuardrail, ...], context: GuardrailContext
) -> None:
    """Complete every check before claiming any quota."""
    from .GuardrailBase import GuardrailBase

    result = evaluate_all(policies, context)
    if not result.allowed:
        raise GuardrailDenied(result)
    for policy in policies:
        if isinstance(policy, GuardrailBase):
            policy.claim(context)


def enforce(policy: IGuardrail, context: GuardrailContext) -> None:
    """Evaluate and claim a standalone guardrail."""
    enforce_all((policy,), context)
