"""Run the direct invocation example locally."""

import asyncio
from dataclasses import replace

from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_direct import DirectInvoker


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

    async def read(resource):
        return {"brief": "Winter issue"}[resource]

    invoker = DirectInvoker(edge=edge, handler=read)
    result = await invoker.invoke(request, context)
    print(result.value)

    try:
        await invoker.invoke(
            replace(request, arguments={"resource": "other"}), context
        )
    except PermissionError:
        print("denied")


if __name__ == "__main__":
    asyncio.run(main())
