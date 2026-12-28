"""Policy-aware sync and async tool execution."""

from typing import Literal
import asyncio
import inspect
import threading
from collections.abc import Mapping
from concurrent.futures import Future, ThreadPoolExecutor, TimeoutError
from contextvars import copy_context
from typing import Any

from pydantic import PrivateAttr

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailDenied
from swarmauri_base.guardrails.enforcement import (
    enforce_all,
    tool_scope,
)

from swarmauri_base.tools.ToolExecutionError import (
    DuplicateToolCallError,
    ToolExecutionTimeoutError,
)
from swarmauri_base.tools.ToolExecutionResult import ToolExecutionResult


from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase


@ComponentBase.register_type(ToolExecutorBase, "ToolExecutor")
class ToolExecutor(ToolExecutorBase):
    """Execute tools with the standard SDK policy and lifecycle."""

    type: Literal["ToolExecutor"] = "ToolExecutor"
    _running: dict[str, Future[Any] | asyncio.Task[Any]] = PrivateAttr(
        default_factory=dict
    )
    _running_lock: threading.RLock = PrivateAttr(
        default_factory=threading.RLock
    )
    _thread_pool: ThreadPoolExecutor = PrivateAttr(
        default_factory=ThreadPoolExecutor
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

    def close(self) -> None:
        """Stop accepting work and wait for running workers to exit."""
        self._thread_pool.shutdown(wait=True, cancel_futures=True)

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        self.close()
