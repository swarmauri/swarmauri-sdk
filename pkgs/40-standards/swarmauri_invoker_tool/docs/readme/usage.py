"""Run the tool invocation example locally."""

import asyncio
from dataclasses import replace

from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_tool import ToolInvoker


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

    class ReadBrief(ToolBase):
        name: str = "read_brief"

        def __call__(self, resource):
            return {"brief": "Winter issue"}[resource]

    invoker = ToolInvoker(edge=edge, tool=ReadBrief())
    result = await invoker.invoke(request, context)
    print(result.value.status, result.value.value)

    failed = await invoker.invoke(
        replace(
            request,
            invocation_id="call-2",
            arguments={"resource": "brief", "unexpected": True},
        ),
        context,
    )
    print(failed.value.status)


if __name__ == "__main__":
    asyncio.run(main())
