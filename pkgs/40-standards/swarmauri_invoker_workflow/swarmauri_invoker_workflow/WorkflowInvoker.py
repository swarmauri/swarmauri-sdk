"""Compose ordered invokers with explicit request mapping between steps."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Literal
from uuid import NAMESPACE_URL, uuid5

from pydantic import Field
from swarmauri_invocationrecords_default import (
    InvocationResult,
    EdgeAuthorizationBinding,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import BoundInvokerBase, InvokerBase
from swarmauri_invocationrecords_default import InvocationRequest
from swarmauri_core.invocations import IInvoker


@dataclass(frozen=True)
class WorkflowStep:
    """Build a child request from the parent and previous result."""

    invoker: IInvoker
    prepare: Callable[[InvocationRequest, Any], InvocationRequest]


@ComponentBase.register_type(InvokerBase, "WorkflowInvoker")
class WorkflowInvoker(BoundInvokerBase):
    """Chain independently bound operations under the same host context."""

    result_type = InvocationResult
    edge: EdgeAuthorizationBinding = Field(frozen=True)
    type: Literal["WorkflowInvoker"] = "WorkflowInvoker"
    steps: tuple[WorkflowStep, ...] = Field(
        min_length=1, exclude=True, repr=False
    )

    async def _dispatch(self, request, context):

        value = None
        for index, step in enumerate(self.steps):
            child = step.prepare(request, value)
            if child.task_id != context.task_id:
                raise PermissionError("Workflow step changed task")
            key = str(uuid5(NAMESPACE_URL, f"{request.invocation_id}:{index}"))
            child = child.revised(
                invocation_id=key,
                parent_execution_id=context.execution_id,
            )
            result = await step.invoker.invoke(child, context)
            if result.invocation_id != key:
                raise ValueError("Workflow result does not match step")
            value = result.value
        return value
