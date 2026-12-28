"""Shared dispatch boundary for local invocation adapters."""

from swarmauri_base.ComponentBase import ComponentBase
import builtins
from abc import abstractmethod
from typing import Any, Literal, ClassVar

from pydantic import Field
from swarmauri_core.invocations import (
    IEdgeAuthorizationBinding,
    IInvocationContext,
    IInvocationRequest,
    IInvocationResult,
)

from .InvokerBase import InvokerBase


@ComponentBase.register_model()
class BoundInvokerBase(InvokerBase):
    """Bind one local operation to an exact host-configured permission ceiling.

    The host authenticates the actor and admits the task before constructing
    the context. A local binding never exchanges or validates grant tokens.
    """

    type: Literal["BoundInvokerBase"] = "BoundInvokerBase"
    result_type: ClassVar[builtins.type[IInvocationResult]]
    edge: IEdgeAuthorizationBinding = Field(frozen=True)

    async def invoke(
        self, request: IInvocationRequest, context: IInvocationContext
    ) -> IInvocationResult:
        """Validate routing and resource scope before calling the adapter."""
        edge = self.edge
        if (
            not request.invocation_id
            or not context.actor
            or not context.task_id
        ):
            raise ValueError(
                "Invocation, actor and task identifiers are required"
            )
        if (
            edge.delegated
            or request.edge_id != edge.edge_id
            or context.actor != edge.caller
            or context.task_id != request.task_id
            or request.operation != edge.operation
            or request.permission not in edge.permissions
            or request.arguments.get("resource") != request.permission.target
        ):
            raise PermissionError("Invocation is outside the local binding")
        bound = request.revised(
            arguments=dict(request.arguments),
            parent_execution_id=context.execution_id,
        )
        return self.result_type(
            request.invocation_id, await self._dispatch(bound, context)
        )

    @abstractmethod
    async def _dispatch(
        self, request: IInvocationRequest, context: IInvocationContext
    ) -> Any:
        """Return the operation value after host binding checks."""
