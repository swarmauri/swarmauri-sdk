"""Policy-aware sync and async tool execution."""

from typing import Literal
import asyncio
import inspect
import threading
from collections.abc import Mapping
from concurrent.futures import Future, ThreadPoolExecutor, TimeoutError
from contextvars import copy_context
from typing import Any

from pydantic import ConfigDict, Field, PrivateAttr
from swarmauri_base.guardrails.ToolGuardrailContextBase import (
    ToolGuardrailContextBase,
)
from swarmauri_core.tools.IToolExecutor import IToolExecutor

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_base.guardrails.enforcement import (
    RUNNER_APPROVAL,
    enforce_all,
    tool_scope,
)

from .ToolExecutionError import (
    DuplicateToolCallError,
    ToolApprovalDeniedError,
    ToolApprovalRequiredError,
    ToolExecutionTimeoutError,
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
    _running: dict[str, Future[Any] | asyncio.Task[Any]] = PrivateAttr(
        default_factory=dict
    )
    _running_lock: threading.RLock = PrivateAttr(
        default_factory=threading.RLock
    )
    _thread_pool: ThreadPoolExecutor = PrivateAttr(
        default_factory=ThreadPoolExecutor
    )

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

    def _register(self, call_id: str | None, operation: Any) -> None:
        if call_id is None:
            return
        with self._running_lock:
            if call_id in self._running:
                raise DuplicateToolCallError(
                    f"Tool call {call_id!r} is already active"
                )
            self._running[call_id] = operation

    def _unregister(self, call_id: str | None, operation: Any) -> None:
        if call_id is None:
            return
        with self._running_lock:
            if self._running.get(call_id) is operation:
                self._running.pop(call_id, None)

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
        return self.policy.guardrail_factory(
            ToolGuardrailContextBase, "swarmauri.tool_guardrail_contexts"
        )(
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

    def execute(
        self,
        tool: Any,
        arguments: Mapping[str, Any],
        *,
        call_id: str | None = None,
        timeout: float | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> ToolExecutionResult:
        request = self._request(tool, arguments, call_id, context)
        try:
            approved = self._approve(request)
        except Exception as exc:
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="failed",
                error=str(exc),
            )
        if not approved:
            return self._denied(request, self.policy.approval_callback is None)

        def invoke() -> Any:
            with tool_scope():
                if self._needs_input_context(asynchronous=False):
                    self.policy.enforce_guardrails(
                        self._guard_context(request, context)
                    )
                result = self._target(tool)(**request.arguments)
                return (
                    asyncio.run(result)
                    if inspect.isawaitable(result)
                    else result
                )

        try:
            with self._running_lock:
                if call_id is not None and call_id in self._running:
                    raise DuplicateToolCallError(
                        f"Tool call {call_id!r} is already active"
                    )
                future = self._thread_pool.submit(invoke)
                self._register(call_id, future)
                future.add_done_callback(
                    lambda operation: self._unregister(call_id, operation)
                )
            value = future.result(
                timeout=timeout if timeout is not None else self.policy.timeout
            )
            if self.policy.output_guardrails:
                enforce_all(
                    self.policy.output_guardrails,
                    self._guard_context(request, context).revised(
                        output=value
                    ),
                )
            return ToolExecutionResult(
                call_id=call_id, tool_name=request.tool_name, value=value
            )
        except GuardrailDenied as exc:
            return self._guard_error(request, exc)
        except DuplicateToolCallError as exc:
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="failed",
                error=str(exc),
            )
        except TimeoutError:
            future.cancel()
            error = ToolExecutionTimeoutError("Tool execution timed out")
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="timed_out",
                error=str(error),
            )
        except Exception as exc:
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="failed",
                error=str(exc),
            )

    async def aexecute(
        self,
        tool: Any,
        arguments: Mapping[str, Any],
        *,
        call_id: str | None = None,
        timeout: float | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> ToolExecutionResult:
        request = self._request(tool, arguments, call_id, context)
        try:
            approved = await self._aapprove(request)
        except Exception as exc:
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="failed",
                error=str(exc),
            )
        if not approved:
            return self._denied(request, self.policy.approval_callback is None)

        async def invoke() -> Any:
            with tool_scope() as cleanup:
                if self._needs_input_context(asynchronous=True):
                    await self.policy.aenforce_guardrails(
                        self._guard_context(request, context)
                    )
                target = self._target(tool)
                if inspect.iscoroutinefunction(target):
                    return await target(**request.arguments)
                worker = self._thread_pool.submit(
                    copy_context().run, target, **request.arguments
                )
                try:
                    result = await asyncio.wrap_future(worker)
                except asyncio.CancelledError:
                    # A running thread can outlive its awaiting task.
                    lease = cleanup.pop_all()
                    worker.add_done_callback(lambda _: lease.close())
                    raise
                return await result if inspect.isawaitable(result) else result

        try:
            with self._running_lock:
                if call_id is not None and call_id in self._running:
                    raise DuplicateToolCallError(
                        f"Tool call {call_id!r} is already active"
                    )
                task = asyncio.create_task(invoke())
                self._register(call_id, task)
                task.add_done_callback(
                    lambda operation: self._unregister(call_id, operation)
                )
            effective_timeout = (
                timeout if timeout is not None else self.policy.timeout
            )
            value = (
                await asyncio.wait_for(task, effective_timeout)
                if effective_timeout
                else await task
            )
            if self.policy.output_guardrails:
                enforce_all(
                    self.policy.output_guardrails,
                    self._guard_context(request, context).revised(
                        output=value
                    ),
                )
            return ToolExecutionResult(
                call_id=call_id, tool_name=request.tool_name, value=value
            )
        except GuardrailDenied as exc:
            return self._guard_error(request, exc)
        except DuplicateToolCallError as exc:
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="failed",
                error=str(exc),
            )
        except asyncio.TimeoutError:
            error = ToolExecutionTimeoutError("Tool execution timed out")
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="timed_out",
                error=str(error),
            )
        except asyncio.CancelledError:
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="cancelled",
                cancelled=True,
            )
        except Exception as exc:
            return ToolExecutionResult(
                call_id=call_id,
                tool_name=request.tool_name,
                status="failed",
                error=str(exc),
            )

    def cancel(self, call_id: str) -> bool:
        with self._running_lock:
            running = self._running.get(call_id)
        if running is None or running.done():
            return False
        if isinstance(running, asyncio.Task):
            running.get_loop().call_soon_threadsafe(running.cancel)
            return True
        return running.cancel()

    async def acancel(self, call_id: str) -> bool:
        return self.cancel(call_id)
