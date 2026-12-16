"""Route resolved prompts through an authorized invocation binding."""

from dataclasses import replace
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import InvokerBase
from swarmauri_core.intents import IIntentResolver
from swarmauri_core.invocations import IInvoker, InvocationResult


@ComponentBase.register_type(InvokerBase, "IntentInvoker")
class IntentInvoker(InvokerBase):
    """Route resolved prompts through an authorized invocation binding."""

    type: Literal["IntentInvoker"] = "IntentInvoker"
    resolver: IIntentResolver = Field(exclude=True, repr=False)
    routes: dict[str, IInvoker] = Field(min_length=1, exclude=True, repr=False)

    async def invoke(self, request, context):
        if (
            not request.invocation_id
            or request.task_id != context.task_id
            or not context.actor
            or not context.task_id
            or request.arguments.get("resource") != request.permission.resource
        ):
            raise PermissionError("Invalid invocation context")
        args = dict(request.arguments)
        prompt = args.pop("prompt", None)
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("A prompt is required")
        intent = await self.resolver.resolve(prompt)
        if intent.operation is None:
            return InvocationResult(request.invocation_id, intent)
        if (
            intent.operation != request.operation
            or intent.operation not in self.routes
        ):
            raise PermissionError(
                "Intent does not match the host-authorized operation"
            )
        result = await self.routes[intent.operation].invoke(
            replace(
                request,
                arguments=args,
                parent_execution_id=context.execution_id,
            ),
            context,
        )
        if result.invocation_id != request.invocation_id:
            raise ValueError("Mismatched invocation result")
        return result
