"""Call a synchronous or asynchronous Python handler with scoped arguments."""

from collections.abc import Callable
from inspect import isawaitable
from typing import Any, Literal

from pydantic import Field
from swarmauri_invocationrecords_default import (
    InvocationResult,
    EdgeAuthorizationBinding,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import BoundInvokerBase, InvokerBase


@ComponentBase.register_type(InvokerBase, "DirectInvoker")
class DirectInvoker(BoundInvokerBase):
    """Return the value from a local document operation without a tool loop."""

    result_type = InvocationResult
    edge: EdgeAuthorizationBinding = Field(frozen=True)
    type: Literal["DirectInvoker"] = "DirectInvoker"
    handler: Callable[..., Any] = Field(exclude=True, repr=False)

    async def _dispatch(self, request, context):
        result = self.handler(**request.arguments)
        return await result if isawaitable(result) else result
