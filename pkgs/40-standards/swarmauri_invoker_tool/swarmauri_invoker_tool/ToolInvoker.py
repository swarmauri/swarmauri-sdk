"""Execute a bound SDK tool through its asynchronous policy-aware executor."""

from swarmauri_standard.tools.ToolExecutor import ToolExecutor
from typing import Literal

from pydantic import Field
from swarmauri_invocationrecords_default import (
    InvocationResult,
    EdgeAuthorizationBinding,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import BoundInvokerBase, InvokerBase
from swarmauri_core.tools.ITool import ITool
from swarmauri_core.tools.IToolExecutor import IToolExecutor


@ComponentBase.register_type(InvokerBase, "ToolInvoker")
class ToolInvoker(BoundInvokerBase):
    """Preserve call IDs, approval decisions and structured failures."""

    result_type = InvocationResult
    edge: EdgeAuthorizationBinding = Field(frozen=True)
    type: Literal["ToolInvoker"] = "ToolInvoker"
    tool: ITool = Field(exclude=True, repr=False)
    executor: IToolExecutor = Field(
        default_factory=ToolExecutor, exclude=True, repr=False
    )

    async def _dispatch(self, request, context):
        return await self.executor.aexecute(
            self.tool,
            request.arguments,
            call_id=request.invocation_id,
            context={"actor": context.actor, "task_id": context.task_id},
        )
