"""Run the workflow invocation example locally."""

import asyncio
from dataclasses import replace

from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_direct import DirectInvoker
from swarmauri_invoker_workflow import WorkflowInvoker, WorkflowStep


async def main():
    permission = Permission("documents:read", "brief", "studio")
    edge = EdgeAuthorizationBinding(
        "read-brief",
        "editor",
        "documents",
        "read",
        (permission,),
        delegated=False,
    )
    context = InvocationContext("editor", "review")
    request = InvocationRequest(
        "call-1",
        edge.edge_id,
        context.task_id,
        "read",
        permission,
        {"resource": "brief"},
    )

    read = DirectInvoker(
        edge=edge, handler=lambda resource: {"brief": "Winter issue"}[resource]
    )
    format_title = DirectInvoker(
        edge=edge, handler=lambda resource, title: title.upper()
    )
    invoker = WorkflowInvoker(
        edge=edge,
        steps=(
            WorkflowStep(read, lambda req, prev: req),
            WorkflowStep(
                format_title,
                lambda req, prev: replace(
                    req, arguments={**req.arguments, "title": prev}
                ),
            ),
        ),
    )
    result = await invoker.invoke(request, context)
    print(result.value)

    next_result = await invoker.invoke(
        replace(request, invocation_id="call-2"), context
    )
    print(next_result.invocation_id)


if __name__ == "__main__":
    asyncio.run(main())
