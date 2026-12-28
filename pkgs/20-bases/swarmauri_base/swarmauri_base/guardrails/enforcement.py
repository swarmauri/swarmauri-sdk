"""Policy admission shared by agents, model adapters and tool executors."""

from collections.abc import Callable
from contextlib import ExitStack, contextmanager
from contextvars import ContextVar

from swarmauri_core.guardrails import (
    IGuardrail,
    IGuardrailContext,
    IGuardrailResult,
)


class GuardrailDenied(PermissionError):
    """An operation was rejected before dispatch."""

    def __init__(self, result: IGuardrailResult):
        self.result = result
        super().__init__(result.reason or "Guardrail denied operation")


def evaluate_all(
    policies: tuple[IGuardrail, ...],
    context: IGuardrailContext,
    *,
    result_factory: Callable[..., IGuardrailResult],
) -> IGuardrailResult:
    """Reject an unbound operation and stop on the first denial."""
    if not policies:
        return result_factory(False, "No policies configured for operation")
    for policy in policies:
        result = policy.evaluate(context)
        if not result.allowed:
            return result
    return result_factory(True)


def prepare_policy(policy: IGuardrail, context: IGuardrailContext):
    """Resolve a single branch without spending quota."""
    from .GuardrailBase import GuardrailBase

    if isinstance(policy, GuardrailBase):
        return policy.prepare(context)
    return policy.evaluate(context), ()


def enforce_all(
    policies: tuple[IGuardrail, ...],
    context: IGuardrailContext,
    *,
    result_factory: Callable[..., IGuardrailResult] | None = None,
) -> None:
    """Claim approved branches only after the entire set has passed."""
    if not policies:
        if result_factory is None:
            raise PermissionError("No policies configured for operation")
        raise GuardrailDenied(
            result_factory(False, "No policies configured for operation")
        )
    claims = []
    for policy in policies:
        result, selected = prepare_policy(policy, context)
        if not result.allowed:
            raise GuardrailDenied(result)
        claims.extend(selected)
    for policy in claims:
        policy.claim(context)


def enforce(policy: IGuardrail, context: IGuardrailContext) -> None:
    """Evaluate and claim a standalone guardrail."""
    enforce_all((policy,), context)


# Identity token supplied only after the runner validates an approval.
RUNNER_APPROVAL = object()
_tool_stack: ContextVar[ExitStack | None] = ContextVar(
    "tool_stack", default=None
)


@contextmanager
def tool_scope():
    """Release temporary claims on exit, including partial admission."""
    with ExitStack() as stack:
        token = _tool_stack.set(stack)
        try:
            yield stack
        finally:
            _tool_stack.reset(token)


def tool_cleanup() -> ExitStack | None:
    return _tool_stack.get()
