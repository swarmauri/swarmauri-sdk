"""Serialize turns on a persistent realtime agent bound to one task."""

import asyncio
from typing import Any, Literal, Protocol, runtime_checkable

from pydantic import Field, PrivateAttr
from swarmauri_invocationrecords_default import (
    InvocationResult,
    EdgeAuthorizationBinding,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import BoundInvokerBase, InvokerBase


@runtime_checkable
class TurnSession(Protocol):
    """A connected agent that returns one complete turn."""

    async def arun(self, input_data: Any) -> Any: ...
    async def aclose(self) -> None: ...


@ComponentBase.register_type(InvokerBase, "SessionInvoker")
class SessionInvoker(BoundInvokerBase):
    """Preserve conversation state and prevent interleaved turns."""

    result_type = InvocationResult
    edge: EdgeAuthorizationBinding = Field(frozen=True)
    type: Literal["SessionInvoker"] = "SessionInvoker"
    session: TurnSession = Field(exclude=True, repr=False)
    task_id: str = Field(min_length=1, frozen=True)
    _turn_lock: asyncio.Lock = PrivateAttr(default_factory=asyncio.Lock)
    _closed: bool = PrivateAttr(default=False)

    async def _dispatch(self, request, context):
        if context.task_id != self.task_id:
            raise PermissionError("Session belongs to another task")
        async with self._turn_lock:
            if self._closed:
                raise RuntimeError("Session closed")
            return await self.session.arun(request.arguments["input"])

    async def aclose(self) -> None:
        """Wait for an active turn and close the session once."""
        async with self._turn_lock:
            if not self._closed:
                await self.session.aclose()
                self._closed = True
