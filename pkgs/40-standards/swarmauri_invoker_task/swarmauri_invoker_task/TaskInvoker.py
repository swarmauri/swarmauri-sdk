"""Start a checkpointed execution under an existing task and named driver."""

from typing import Literal

from pydantic import Field
from swarmauri_invocationrecords_default import (
    InvocationResult,
    EdgeAuthorizationBinding,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import BoundInvokerBase, InvokerBase
from swarmauri_core.executions import IExecutionController


@ComponentBase.register_type(InvokerBase, "TaskInvoker")
class TaskInvoker(BoundInvokerBase):
    """Return control to the caller before the first driver step."""

    result_type = InvocationResult
    edge: EdgeAuthorizationBinding = Field(frozen=True)
    type: Literal["TaskInvoker"] = "TaskInvoker"
    controller: IExecutionController = Field(exclude=True, repr=False)
    driver: str = Field(min_length=1)

    async def _dispatch(self, request, context):
        return self.controller.start(
            task_id=context.task_id,
            driver=self.driver,
            state={
                "invocation_id": request.invocation_id,
                "operation": request.operation,
                "arguments": request.arguments,
            },
            parent_id=context.execution_id,
        )
