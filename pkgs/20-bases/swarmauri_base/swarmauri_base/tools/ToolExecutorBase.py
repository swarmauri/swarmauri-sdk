"""Policy-aware sync and async tool execution."""

from typing import Literal
import asyncio
import inspect
from collections.abc import Mapping
from typing import Any

from pydantic import ConfigDict, Field
from swarmauri_core.tools.IToolExecutor import IToolExecutor

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_base.guardrails.enforcement import (
    RUNNER_APPROVAL,
)

from .ToolExecutionError import (
    ToolApprovalDeniedError,
    ToolApprovalRequiredError,
)
from .ToolExecutionPolicy import ToolExecutionPolicy
from .ToolExecutionRequest import ToolExecutionRequest
from .ToolExecutionResult import ToolExecutionResult


@ComponentBase.register_model()
class ToolExecutorBase(IToolExecutor, ComponentBase):
    resource: str = Field(
        default=ResourceTypes.TOOL_EXECUTOR.value, frozen=True
    )
    type: Literal["ToolExecutorBase"] = "ToolExecutorBase"
    policy: ToolExecutionPolicy = Field(default_factory=ToolExecutionPolicy)
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    @staticmethod
    def _target(tool: Any) -> Any:
        return getattr(tool, "call", tool)

    @classmethod
    def _request(
        cls,
        tool: Any,
        arguments: Mapping[str, Any],
        call_id: str | None,
        context: Mapping[str, Any] | None,
    ) -> ToolExecutionRequest:
        execution_context = dict(context or {})
        return ToolExecutionRequest(
            call_id=call_id,
            tool_name=str(
                getattr(
                    tool,
                    "name",
                    getattr(tool, "__name__", type(tool).__name__),
                )
            ),
            arguments=dict(arguments),
            session_id=execution_context.get("session_id"),
            conversation_id=execution_context.get("conversation_id"),
            provider_name=execution_context.get("provider_name"),
            correlation=dict(execution_context.get("correlation") or {}),
        )

    def _approve(self, request: ToolExecutionRequest) -> bool:
        if not self.policy.require_approval:
            return True
        callback = self.policy.approval_callback
        if callback is None:
            return not self.policy.deny_without_callback
        decision = callback(request)
        if inspect.isawaitable(decision):
            try:
                asyncio.get_running_loop()
            except RuntimeError:
                decision = asyncio.run(decision)
            else:
                raise RuntimeError(
                    "Use aexecute() with an async approval callback"
                )
        return bool(decision)

    async def _aapprove(self, request: ToolExecutionRequest) -> bool:
        if not self.policy.require_approval:
            return True
        callback = self.policy.approval_callback
        if callback is None:
            return not self.policy.deny_without_callback
        decision = callback(request)
        if inspect.isawaitable(decision):
            decision = await decision
        return bool(decision)

    @staticmethod
    def _denied(
        request: ToolExecutionRequest, missing: bool = False
    ) -> ToolExecutionResult:
        error = (
            ToolApprovalRequiredError("Tool approval callback is required")
            if missing
            else ToolApprovalDeniedError("Tool execution was denied")
        )
        return ToolExecutionResult(
            call_id=request.call_id,
            tool_name=request.tool_name,
            status="denied",
            error=str(error),
        )

    def _needs_input_context(self, *, asynchronous: bool) -> bool:
        """Skip only the default no-op hooks, never custom enforcement."""
        policy = self.policy
        return (
            policy.guard is not None
            or bool(policy.guardrails)
            or type(policy).enforce_guardrails
            is not ToolExecutionPolicy.enforce_guardrails
            or (
                asynchronous
                and type(policy).aenforce_guardrails
                is not ToolExecutionPolicy.aenforce_guardrails
            )
        )

    def _guard_context(self, request, context):
        metadata = dict(context or {})
        metadata["human_approved"] = metadata.pop(
            "_runner_approval", None
        ) is RUNNER_APPROVAL or (
            self.policy.require_approval
            and self.policy.approval_callback is not None
        )
        return self.policy.tool_context_type(
            "tool.execute",
            input=request.arguments,
            tool_name=request.tool_name,
            call_id=request.call_id,
            metadata=metadata,
        )

    @staticmethod
    def _guard_error(request, exc):
        return ToolExecutionResult(
            call_id=request.call_id,
            tool_name=request.tool_name,
            status="denied" if isinstance(exc, GuardrailDenied) else "failed",
            error=str(exc),
        )
