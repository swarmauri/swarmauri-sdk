import asyncio

from swarmauri_invocationrecords_default import (
    InvocationResult,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.invocations import IInvoker
from swarmauri_permission_default import Permission
from swarmauri_intentresolver_rule import RuleIntentResolver
from swarmauri_invoker_intent import IntentInvoker


class BriefReader(IInvoker):
    """Serve one authorized document from memory."""

    async def invoke(self, request, context):
        if (
            context != InvocationContext("editor", "review")
            or request.task_id != context.task_id
            or request.edge_id != "docs"
            or request.operation != "read"
            or request.permission != Permission("read", "brief", "studio")
            or request.arguments != {"resource": "brief"}
        ):
            raise PermissionError("Document access denied")
        return InvocationResult(request.invocation_id, "Winter issue")


async def main():
    permission = Permission("read", "brief", "studio")
    reader = BriefReader()
    resolver = RuleIntentResolver(routes={"show brief": "read"})
    invoker = IntentInvoker(resolver=resolver, routes={"read": reader})
    context = InvocationContext("editor", "review")
    request = InvocationRequest(
        "call-1",
        "docs",
        "review",
        "read",
        permission,
        {"resource": "brief", "prompt": "show"},
    )
    result = await invoker.invoke(request, context)
    print(result.value.question)


if __name__ == "__main__":
    asyncio.run(main())
