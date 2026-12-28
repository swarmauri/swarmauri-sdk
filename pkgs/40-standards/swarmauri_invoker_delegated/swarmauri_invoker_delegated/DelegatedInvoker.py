"""Require a delegated grant before routing a request to a service."""

from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import InvokerBase
from swarmauri_invoker_default import DefaultInvoker


@ComponentBase.register_type(InvokerBase, "DelegatedInvoker")
class DelegatedInvoker(InvokerBase):
    """Reject workload-only routes."""

    type: Literal["DelegatedInvoker"] = "DelegatedInvoker"
    backend: DefaultInvoker = Field(exclude=True, repr=False)

    async def invoke(self, request, context):
        """Require grant narrowing before dispatch."""
        return await self.backend.invoke(
            request, context, require_delegation=True
        )
