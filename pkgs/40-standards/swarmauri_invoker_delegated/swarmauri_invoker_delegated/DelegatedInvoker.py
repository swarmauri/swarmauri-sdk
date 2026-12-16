"""Require a delegated grant before routing a request to a service."""

from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import InvokerBase
from swarmauri_invoker_default import (
    DefaultInvoker,
    DelegatedAuthorityStrategy,
)


@ComponentBase.register_type(InvokerBase, "DelegatedInvoker")
class DelegatedInvoker(InvokerBase):
    """Reject workload-only routes even when they would otherwise accept the request."""

    type: Literal["DelegatedInvoker"] = "DelegatedInvoker"
    backend: DefaultInvoker = Field(exclude=True, repr=False)

    async def invoke(self, request, context):
        """Require grant narrowing before routing through the default invoker."""
        edge = self.backend.edges[request.edge_id]
        strategy = self.backend.authorities.get(request.edge_id)
        if (
            not request.invocation_id
            or not context.grant_id
            or not edge.delegated
            or edge.edge_id != request.edge_id
            or not isinstance(strategy, DelegatedAuthorityStrategy)
        ):
            raise PermissionError(
                "A delegated edge and task grant are required"
            )
        return await self.backend.invoke(request, context)
