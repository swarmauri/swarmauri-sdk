"""Publish a scoped invocation event and await publisher acknowledgement."""

from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any, Literal

from pydantic import Field
from swarmauri_invocationrecords_default import (
    InvocationResult,
    EdgeAuthorizationBinding,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import BoundInvokerBase, InvokerBase
from swarmauri_invocationrecords_default import InvocationRequest


@dataclass(frozen=True)
class InvocationEvent:
    """A topic and scoped request, without the caller's grant."""

    topic: str
    request: InvocationRequest


@ComponentBase.register_type(InvokerBase, "EventInvoker")
class EventInvoker(BoundInvokerBase):
    """Separate event publication from the subscriber's processing lifetime."""

    result_type = InvocationResult
    edge: EdgeAuthorizationBinding = Field(frozen=True)
    type: Literal["EventInvoker"] = "EventInvoker"
    topic: str = Field(min_length=1)
    publish: Callable[[InvocationEvent], Awaitable[Any]] = Field(
        exclude=True, repr=False
    )

    async def _dispatch(self, request, context):
        return await self.publish(InvocationEvent(self.topic, request))
